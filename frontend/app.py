import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Interview Copilot",
    page_icon="🤖",
    layout="wide"
)

if "resume_data" not in st.session_state:
    st.session_state.resume_data = None

if "candidate" not in st.session_state:
    st.session_state.candidate = ""

if "current_question" not in st.session_state:
    st.session_state.current_question = ""

if "question_number" not in st.session_state:
    st.session_state.question_number = 1

if "total_questions" not in st.session_state:
    st.session_state.total_questions = 0

if "finished" not in st.session_state:
    st.session_state.finished = False

if "report" not in st.session_state:
    st.session_state.report = ""

if "score" not in st.session_state:
    st.session_state.score = None

if "feedback" not in st.session_state:
    st.session_state.feedback = ""


st.title("🤖 AI Interview Copilot")
st.write("Upload your resume and generate interview questions.")
st.divider()

uploaded_file = st.file_uploader(
    "Choose Resume (PDF)",
    type=["pdf"]
)

if uploaded_file:
    if st.button("Upload Resume"):
        with st.spinner("Analyzing Resume..."):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file,
                    "application/pdf"
                )
            }

            response = requests.post(
                f"{BACKEND_URL}/upload-resume",
                files=files
            )

            if response.status_code == 200:
                data = response.json()

                st.session_state.resume_data = data["resume_analysis"]
                st.session_state.candidate = data["candidate"]
                st.session_state.current_question = data["question"]
                st.session_state.total_questions = data["total_questions"]
                st.session_state.question_number = 1
                st.session_state.finished = False
                st.session_state.report = ""
                st.session_state.score = None
                st.session_state.feedback = ""
                st.success("Resume Uploaded Successfully!")
                st.rerun()

            else:
                st.error("Backend Error")


if st.session_state.resume_data:
    st.divider()
    st.header("Resume Analysis")
    st.json(st.session_state.resume_data)


if st.session_state.current_question:
    st.divider()
    st.header("Interview")
    st.success(f"Candidate : {st.session_state.candidate}")
    st.write(
        f"### Question {st.session_state.question_number} of {st.session_state.total_questions}"
    )

    st.info(st.session_state.current_question)

    answer = st.text_area(
    "Your Answer",
    key=f"answer_{st.session_state.question_number}",
    height=180
)

    if st.button("Submit Answer"):
        if answer.strip() == "":
            st.warning("Please enter an answer.")

        else:
            response = requests.post(
                f"{BACKEND_URL}/submit-answer",
                json={
                    "answer": answer
                }
            )

            result = response.json()

            if "score" in result:
                st.session_state.score = result["score"]

            if "feedback" in result:
                st.session_state.feedback = result["feedback"]

            if result["finished"]:
                st.session_state.finished = True
                st.session_state.report = result["report"]
                st.session_state.current_question = ""

            else:
                st.session_state.current_question = result["question"]
                st.session_state.question_number += 1

            st.rerun()

if st.session_state.score is not None:
    st.success(f"Score : {st.session_state.score}/10")
    st.info(st.session_state.feedback)

if st.session_state.finished:
    st.balloons()
    st.header("Interview Report")
    st.write(st.session_state.report)