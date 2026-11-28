import random

flashcard_decks = {
    "Capitals_Europe": [
        ["What is the capital of Germany? ", "Something"]
    ],
    "Capitals_US":[
        ["What is the capital of Alabama? ", "Montgomery"],
        ["What is the capital of Alaska? ", "Juneau"],
        ["What is the capital of Arizona? ", "Phoenix"],
        ["What is the capital of Arkansas? ", "Little Rock"],
        ["What is the capital of California? ", "Sacramento"]
    ]
}

def play_quiz(subject):
    print(f"\n---Starting {subject} quiz---")
    questions = flashcard_decks[subject]
    answers = []
    for pair in questions:
        answers.append(pair[1])

    score = 0
    missed_questions = []

    for qa_pair in questions:
        question = qa_pair[0]
        correct = qa_pair[1]

        wrong_answers = list(answers)
        wrong_answers.remove(correct)
        
        answer_choices = random.sample(wrong_answers, 3)
        answer_choices.append(correct)
        random.shuffle(answer_choices)

        print(f"\n{question}")
        print(f"A. {answer_choices[0]}")
        print(f"B. {answer_choices[1]}")
        print(f"C. {answer_choices[2]}")
        print(f"D. {answer_choices[3]}")

        guess = input("Enter A, B, C, or D: ").strip().upper()

        letters = {
            "A": answer_choices[0],
            "B": answer_choices[1],
            "C": answer_choices[2],
            "D": answer_choices[3]
        }
        if letters.get(guess) == correct:
            print("Correct!\n")
            score += 1
        else:
            print("Incorrect. You will have another chance at this question.")
            missed_questions.append(qa_pair)

    print(f"Your quiz is finished! You scored {score} out of {len(questions)}")
    return missed_questions


def missed_ques_quiz(subject, missed_ques):
    print(f"\n---Starting {subject} Reattempt---\n")
    reattempt_questions = missed_ques
    answers = []
    for pair in flashcard_decks[subject]:
        answers.append(pair[1])
    score = 0
    missed_questions = []

    for qa_pair in reattempt_questions:
            question = qa_pair[0]
            correct = qa_pair[1]
    
            wrong_answers = list(answers)
            wrong_answers.remove(correct)
            
            answer_choices = random.sample(wrong_answers, 3)
            answer_choices.append(correct)
            random.shuffle(answer_choices)
    
            print(f"\n{question}")
            print(f"A. {answer_choices[0]}")
            print(f"B. {answer_choices[1]}")
            print(f"C. {answer_choices[2]}")
            print(f"D. {answer_choices[3]}")
    
            guess = input("Enter A, B, C, or D (or type HINT): ").strip().upper()
            

            letters = {
                "A": answer_choices[0],
                "B": answer_choices[1],
                "C": answer_choices[2],
                "D": answer_choices[3]
            }
            if letters.get(guess) == correct:
                print("Correct!\n")
                score += 1
            elif guess == "hint" or guess == "HINT":
                print(correct[0] + ("_" * (len(correct) - 1)))
                guess = input("Enter A, B, C, or D: ").strip().upper()
            else:
                print("Incorrect. You will have another chance at this question.")
                missed_questions.append(qa_pair)
    
    print(f"Your reattempt is finished! You scored {score} out of {len(reattempt_questions)}")
    return missed_questions

print("\nWelcome to your online quiz center. You will have the opportunity to keep answering questions until you get them correct.")
print("\nTopics available to be quizzed on:")
print("European Capital Cities (enter \"Capitals_Europe\" below)")
print("United States Capital Cities (enter \"Capitals_US\" below)")

subject = input("Enter what topic from above you would liked to quizzed on: ")
if subject not in flashcard_decks:
    subject = input("That is not a valid topic name. Please enter a valid name from above: ")
missed = play_quiz(subject)

retake_count = 0
while len(missed) > 0:
    retake_count += 1
    missed = missed_ques_quiz(subject, missed)

print("\nAmazing! You were able to get all the questions from the deck correct!")
print(f"\nTotal retakes needed: {retake_count}\n")


