
questions = ["What is your real first name? ", "What is the name of our cat? ", "How many kids do you have? ", "Out of 10, How much does your son love you? ", "True or False: You work at home. "]
answers = ["tracy", "charlie", "3", "10", "true"]

print("Welcome to the Trivia Quiz! ")

choice = input("How many questions (1-5)? ")
while choice not in ["1", "2", "3", "4", "5"]:
    choice = input("Please type a number from 1 to 5: ")

def run_quiz(num_questions):
    score = 0
    for i in range(num_questions):
        print("Use all lowercase letters")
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
