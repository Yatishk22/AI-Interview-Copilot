from pydantic import BaseModel, Field
from typing import List


class ResumeData(BaseModel):
    file_name: str
    file_path: str
    resume_text: str

class ResumeAnalysis(BaseModel):
    candidate_name: str
    skills: list[str]
    projects: list[str]
    experience: list[str]
    education: list[str]

class InterviewResponse(BaseModel):
    question: str
    answer: str
    score: int
    feedback: str

class InterviewState(BaseModel):
    candidate_name: str
    questions: List[str]
    current_question: int = 0
    responses: List[InterviewResponse] = Field(default_factory=list)
    interview_completed: bool = False

class StartInterviewRequest(BaseModel):
    resume_text: str
    
class SubmitAnswerRequest(BaseModel):
    answer: str