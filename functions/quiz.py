from functions.common_function import clearTerminal
import json

def startQuiz(category):

  with open("data/questions.json") as file:
    questions = json.load(file)

  filteredQuestions = [q for q in questions if q["category"] == category]
  set = 0
  questionsSet = filteredQuestions[set*5:(set+1)*5]
  set += 1

  playQuiz(questionsSet, category)


def playQuiz(questionSet, category):
  for index, question in enumerate(questionSet, start=1):
    # clearTerminal()
    print(f"===== {category.upper()} =====\nQuestion {index} of {len(questionSet)}\n")
    print(f"Q: {question['question']}\n")
    print(f"A: {question['options']['A']}")
    print(f"B: {question['options']['B']}")
    print(f"C: {question['options']['C']}")
    print(f"D: {question['options']['D']}")
    answer = input("Your answer: ")

    if(answer == question['answer']):
      print("Correct!")

      # Explanation:
      # The ** operator performs exponentiation.
      # 2 ** 3 equals 8.

      # Press Enter to continue...
    else:
      print("Incorrect!")
