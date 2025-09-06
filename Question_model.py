class Question:
    def __init__(self, question_text,question_answer ):
        self.question_text = question_text
        self.question_answer = question_answer

    def __str__(self):
        return f'Question: {self.question_text}, Answer: {self.question_answer}'




