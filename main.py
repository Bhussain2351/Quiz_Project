from Question_model import Question
from quiz_questions import question_data
from Quiz_brain import QuizBrain

Question_bunch=[]
for question in question_data:
    question_text = question["question"]
    question_answer = question["correct_answer"]
    my_question = Question(question_text, question_answer)
    Question_bunch.append(my_question)

quiz=QuizBrain(Question_bunch)
while quiz.still_has_questions():
    quiz.next_question()

print("You've completed the quiz.")
print(f"Your final score was: {quiz.score}/{quiz.question_number}")

