from fastapi import FastAPI, UploadFile, File
import os
from backend.app.agents.report_agent import ReportAgent
from backend.app.services.pdf_service import (save_uploaded_file,extract_text_from_pdf)
from backend.app.models.schemas import ResumeData
from backend.app.agents.resume_agent import ResumeAgent
from backend.app.agents.question_agent import QuestionAgent
from backend.app.graph.interview_graph import InterviewManager
from backend.app.models.schemas import (StartInterviewRequest,SubmitAnswerRequest,)
from backend.app.agents.evaluation_agent import EvaluationAgent

# Create the FastAPI application
app = FastAPI()
resume_agent = ResumeAgent()
question_agent = QuestionAgent()
interview_manager = InterviewManager()
evaluation_agent = EvaluationAgent()
report_agent = ReportAgent()

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Interview Copilot"
    }

@app.post("/start-interview")
def start_interview(request: StartInterviewRequest):

    analysis = resume_agent.analyze_resume(request.resume_text)
    questions = question_agent.generate_questions(analysis)
    interview_manager.start_interview(candidate_name=analysis["candidate_name"],questions=questions)

    return {
        "candidate": analysis["candidate_name"],
        "question": interview_manager.get_current_question()
    }

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    file_path = save_uploaded_file(file)
    resume_text = extract_text_from_pdf(file_path)
    analysis = resume_agent.analyze_resume(resume_text)
    questions = question_agent.generate_questions(analysis)

    interview_manager.start_interview(
    candidate_name=analysis["candidate_name"],
    questions=questions
)

    return {
    "candidate": analysis["candidate_name"],
    "resume_analysis": analysis,
    "question": interview_manager.get_current_question(),
    "total_questions": len(questions)
}


@app.post("/submit-answer")
def submit_answer(request: SubmitAnswerRequest):

    question = interview_manager.get_current_question()
    if question is None:
        interview_manager.end_interview()
        report = report_agent.generate_report(interview_manager.state)

        return {
            "finished": True,
            "score": 0,
            "feedback": "Interview Completed",
            "report": report
        }

    result = evaluation_agent.evaluate_answer(
        question,
        request.answer
    )

    interview_manager.submit_answer(
        request.answer,
        result["score"],
        result["feedback"]
    )
    print("Current Index :", interview_manager.state.current_question)
    print("Total :", len(interview_manager.state.questions))

    if interview_manager.has_next_question():

        return {"finished": False,
                "score": result["score"],
                "feedback": result["feedback"],
                "question": interview_manager.get_current_question()}
    interview_manager.end_interview()
    report = report_agent.generate_report(interview_manager.state)
    return {
    "finished": True,
    "score": result["score"],
    "feedback": result["feedback"],
    "report": report
}

@app.get("/interview-state")
def interview_state():

    return interview_manager.state

@app.post("/reset")
def reset():

    interview_manager.state = None
    return {"message":"Interview Reset Successfully"}

@app.get("/health")
def health():
    return {
        "status": "Backend is running"
    }