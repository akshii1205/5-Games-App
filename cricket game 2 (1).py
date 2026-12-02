import random

def get_user_input(prompt):
    while True:
        try:
            n = int(input(prompt))
            if 1 <= n <= 6:
                return n
            else:
                print("Please enter a number between 1 and 6.")
        except ValueError:
            print("Please enter a valid number.")

def user_batting():
    runs = 0
    wickets = 0
    balls = 0
    print("\nYou are BATTING!")
    while wickets < 2 and balls < 12:
        user = get_user_input("Your shot (1-6): ")
        comp = random.randint(1, 6)
        print(f"Computer bowls: {comp}")
        if user == comp:
            wickets += 1
            print("Oh no! You're OUT!")
        else:
            runs += user
            print(f"Runs scored: {user}")
        balls += 1
        print(f"Score: {runs}/{wickets} | Balls left: {12 - balls}\n")
    print(f"Your Innings Over! Final Score: {runs}/{wickets}\n")
    return runs

def user_bowling():
    runs = 0
    wickets = 0
    balls = 0
    print("\nYou are BOWLING!")
    while wickets < 2 and balls < 12:
        user = get_user_input("Your bowl (1-6): ")
        comp = random.randint(1, 6)
        print(f"Computer bats: {comp}")
        if user == comp:
            wickets += 1
            print("You got a wicket!")
        else:
            runs += comp
            print(f"Computer scores: {comp}")
        balls += 1
        print(f"Computer Score: {runs}/{wickets} | Balls left: {12 - balls}\n")
    print(f"Computer Innings Over! Final Score: {runs}/{wickets}\n")
    return runs

print("""
~~~~~~~~~~ Simple Cricket Game ~~~~~~~~~~

Instructions:
- Enter a number between 1 and 6 for each ball.
- If your number matches the computer's, it's a wicket.
- 2 wickets, 12 balls per side.
""")

# Toss
user_call = input("Toss! Choose heads or tails: ").strip().lower()
toss_result = random.choice(["heads", "tails"])
if user_call == toss_result:
    print("You won the toss!")
    choice = input("Bat or bowl first? (bat/bowl): ").strip().lower()
    if choice == "bat":
        user_first = "bat"
    else:
        user_first = "bowl"
else:
    print("You lost the toss!")
    user_first = random.choice(["bat", "bowl"])
    print(f"Computer chooses to {user_first} first.")

# First Innings
if user_first == "bat":
    user_score = user_batting()
    print(f"Computer needs {user_score + 1} runs to win.\n")
    comp_score = user_bowling()
else:
    comp_score = user_bowling()
    print(f"You need {comp_score + 1} runs to win.\n")
    user_score = user_batting()

# Result
print("~~~~~~~~~~ Result ~~~~~~~~~~")
if user_score > comp_score:
    print(f"Congratulations! You win by {user_score - comp_score} runs!")
elif comp_score > user_score:
    print(f"Computer wins by {comp_score - user_score} runs. Better luck next time!")
else:
    print("It's a tie!")
