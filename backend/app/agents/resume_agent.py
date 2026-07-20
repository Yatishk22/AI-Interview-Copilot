from backend.app.services.llm_service import LLMService
import json
from backend.app.utils.helpers import clean_json
class ResumeAgent:

    def __init__(self):

        self.llm = LLMService()

    def analyze_resume(self, resume_text):

        prompt = f"""
    You are an AI Resume Analyzer.

    Read the resume carefully.

    Return ONLY a valid JSON object.

    Do not write explanations.

    Do not write markdown.

    Do not use triple backticks.

    Return this format exactly:

    {{
        "candidate_name":"",
        "skills":[],
        "projects":[],
        "experience":[],
        "education":[]
    }}

    Resume:

    {resume_text}
    """

        answer = self.llm.ask_llm(prompt)

        print("\n========== GEMMA OUTPUT ==========")
        print(answer)
        print("==================================")

        result = clean_json(answer)

        return result