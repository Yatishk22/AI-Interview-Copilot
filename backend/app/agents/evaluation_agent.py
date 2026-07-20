from backend.app.services.llm_service import LLMService
import json

class EvaluationAgent:

    def __init__(self):

        self.llm = LLMService()

    def evaluate_answer(self, question, answer):
        prompt = f"""
You are an experienced technical interviewer.

Evaluate the candidate's answer.

Question:
{question}

Candidate Answer:
{answer}

Return ONLY valid JSON.

Format:

{{
    "score": 0,
    "feedback": ""
}}

Rules:

- Score should be between 0 and 10.
- Give one short constructive feedback.
- Do not return markdown.
- Do not explain anything outside JSON.
"""
        response = self.llm.ask_llm(prompt)
        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()


        try:
            result = json.loads(response)
            return result

        except Exception:
            return {
                "score":0,
                "feedback":"Model returned invalid response."
            }