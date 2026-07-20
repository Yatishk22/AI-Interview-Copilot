from backend.app.services.llm_service import LLMService
from backend.app.utils.helpers import clean_json

class QuestionAgent:

    def __init__(self):
        self.llm = LLMService()

    def generate_questions(self, resume_analysis):

        prompt = f"""
You are an expert technical interviewer.

Generate exactly 10 interview questions.

Return ONLY a JSON array.

Example:

[
    "What is Python?",
    "Explain FastAPI.",
    "What is RAG?"
]

Resume:

{resume_analysis}
"""

        response = self.llm.ask_llm(prompt)

        print("\n========== QUESTION RAW ==========")
        print(response)
        print("==================================")

        try:
            questions = clean_json(response)

            if not isinstance(questions, list):
                raise Exception("LLM did not return a list.")

            return questions

        except Exception as e:
            print("Question Parsing Error:", e)
            raise