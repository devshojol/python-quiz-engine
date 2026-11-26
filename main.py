from functions.show_category import showCategory
from functions.common_function import clearTerminal
from functions.quiz import startQuiz
import subprocess
import os

selectedOption = input("\n===== PYTHON QUIZ ENGINE =====\n\n1. Start Quiz\n2. View Quiz History\n3. Exit\n\nChoose an option:")

if selectedOption == "1":
  selectedCategory = showCategory()
  startQuiz(selectedCategory)

elif selectedOption == "2":
  pass
else:
  clearTerminal()
