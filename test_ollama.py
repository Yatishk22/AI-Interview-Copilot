import json

from backend.app.graph.workflow import graph


with open("data/resume_analysis.json", "r") as file:
    resume = json.load(file)


result = graph.invoke(
    {
        "resume_text": json.dumps(resume),

        "resume_analysis": {},

        "questions": [],

        "current_question": 0,

        "responses": [],

        "report": ""
    }
)

print("\n========== FINAL STATE ==========\n")

print(result)