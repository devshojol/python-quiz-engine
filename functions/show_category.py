import json

def showCategory():
  with open("data/questions.json", "r") as file:
    questions = json.load(file)
    categories = set(question["category"] for question in questions)

    print("===== SELECT QUIZ CATEGORY =====\n\n")
    categoryNumber = 1
    for category in categories:
      print(f"{categoryNumber}. {category}")
      categoryNumber += 1

    selectedCategory = input("\n\nChoose a category:")

    return list(categories)[int(selectedCategory) - 1]
