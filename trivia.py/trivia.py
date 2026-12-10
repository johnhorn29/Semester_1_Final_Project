
questions = ["1: How Many States Are There in The United States of America? ", "2: What Sport Does Lebron James Play? ",
              "3: What is the Biggest Ocean? (Don't include the word Ocean) ", "4: How Many Legs Does a Spider Have? ",
             "5: What do Caterpillars Turn Into? "]
answers = ["50", "basketball", "pacific", "8", "butterfly"]

print("Welcome to the Trivia Quiz! ")

choice = input("How many questions (1-5)? ")
while choice not in ["1", "2", "3", "4", "5"]:
    choice = input("Please type a number from 1 to 5: ")

def run_quiz(num_questions):
    score = 0
    for i in range(num_questions):
        print("Use All Lowercase Letters For Your Answer")
        guess = input(questions[i])
        if guess == answers[i]:
            print("Correct!")
            score = score + 1
        else:
            print("Wrong. The answer is " + answers[i])
    return score
total = int(choice)
final_score = run_quiz(total)
print("You got " + str(final_score) + " out of " + str(total))
