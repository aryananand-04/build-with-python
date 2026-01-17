# Quiz

import data
from question_model import Question
from quiz_brain import QuizBrain


use_original = False

question_bank = []
if use_original:
    for dic in data.original_question_data:
        question_bank.append(Question(dic["text"], dic["answer"]))
else:
    for dic in data.question_data:
        question_bank.append(Question(dic["question"], dic["correct_answer"]))

qb = QuizBrain(question_bank)
while qb.still_has_questions():
    qb.next_question()
print(f"Your final score is: {qb.score}/{qb.question_number}.")
