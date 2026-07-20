from backend.app.services.llm_service import LLMService


class ReportAgent:

    def __init__(self):
        self.llm = LLMService()

    def generate_report(self, interview_state):

        prompt = f"""
You are a Senior Technical Interviewer.

Below is the complete interview data.

{interview_state}

Generate a professional interview report.

Rules:
- Calculate the overall score out of 10 using all question scores.
- Use the interview responses and feedback.
- Keep the report concise.
- Do NOT use Markdown.
- Do NOT use bullet symbols like *, #, or ```.

Return exactly in this format:

====================================================

AI INTERVIEW REPORT

Candidate Name:
<name>

Overall Score:
<x.x>/10

Performance Summary:
<2-3 lines>

Strengths:
- Point 1
- Point 2
- Point 3

Areas for Improvement:
- Point 1
- Point 2
- Point 3

Question-wise Evaluation:

Question 1
Score:
Feedback:

Question 2
Score:
Feedback:

Question 3
Score:
Feedback:

...
Continue for every question.

Final Recommendation:

One of:
Excellent Candidate
Good Candidate
Average Candidate
Needs Improvement

====================================================
"""

        report = self.llm.ask_llm(prompt)

        return report