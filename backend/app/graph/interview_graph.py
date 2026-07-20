from backend.app.models.schemas import InterviewState
from backend.app.models.schemas import InterviewResponse

class InterviewManager:

    def __init__(self):

        self.state = None

    def start_interview(self, candidate_name, questions):

        self.state = InterviewState(
            candidate_name=candidate_name,
            questions=questions
        )

        return self.state
    
    def get_current_question(self):

        if self.state is None:
            return None

        if self.state.current_question >= len(self.state.questions):
            return None

        return self.state.questions[self.state.current_question]
    
    def submit_answer(self, answer, score, feedback):

        if not self.has_next_question():
            return

        current_question = self.state.questions[self.state.current_question]

        response = InterviewResponse(
            question=current_question,
            answer=answer,
            score=score,
            feedback=feedback
        )

        self.state.responses.append(response)

        self.state.current_question += 1

    def has_next_question(self):

        return self.state.current_question < len(self.state.questions)
    
    def end_interview(self):

        self.state.interview_completed = True