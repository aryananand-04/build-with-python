# Quizzler

import data
from question_model import Question
from quiz_brain import QuizBrain
from ui import QuizInterface


question_bank = []
for dic in data.load_data():
    question_bank.append(Question(dic["question"], dic["correct_answer"]))

qb = QuizBrain(question_bank)
qi = QuizInterface(qb)
