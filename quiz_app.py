# ------------------------------------------------------
# Copyright (c) 2026 Antonis Koukoumelas. All rights reserved.
# Αυτό το project δημιουργήθηκε από Antonis Koukoumelas.
# ------------------------------------------------------

# quiz_app.py

# Ερωτήσεις και απαντήσεις
quiz = {
    "Τι είναι η Python;": "programming language",
    "Ποιο πλήκτρο χρησιμοποιείται για αποθήκευση;": "ctrl+s",
    "2 + 2 = ?": "4",
    "Τι σημαίνει CPU;": "central processing unit",
    "Ποια γλώσσα χρησιμοποιείται για web development;": "html"
}

score = 0

for question, answer in quiz.items():
    user_answer = input(question + " ")
    if user_answer.strip().lower() == answer.lower():
        print("Σωστό!")
        score += 1
    else:
        print("Λάθος! Σωστή απάντηση:", answer)

print(f"\nΤο σκορ σου: {score}/{len(quiz)}")

# Αποθήκευση αποτελεσμάτων
with open("quiz_scores.txt", "a") as f:
    f.write(f"Score: {score}/{len(quiz)}\n")

print("Το αποτέλεσμα αποθηκεύτηκε στο quiz_scores.txt")
