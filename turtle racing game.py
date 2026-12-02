import turtle
import random

# Screen setup
screen = turtle.Screen()
screen.title("Turtle Racing Game")
screen.bgcolor("#f7cac9")  # Soft pink

# Draw track lanes and finish line
track_drawer = turtle.Turtle()
track_drawer.hideturtle()
track_drawer.speed(0)
track_drawer.penup()
start_x = -200
finish_x = 250
lanes = [100, -100]
colors = ["#77dd77", "#779ecb"]  # Green, Blue

# Draw lanes
for idx, y in enumerate(lanes):
    track_drawer.goto(start_x, y + 40)
    track_drawer.pendown()
    track_drawer.pensize(3)
    track_drawer.pencolor(colors[idx])
    track_drawer.forward(finish_x - start_x + 60)
    track_drawer.penup()

# Draw finish line
track_drawer.goto(finish_x, 130)
track_drawer.pendown()
track_drawer.pensize(8)
track_drawer.pencolor("#ff6961")  # Red
track_drawer.right(90)
track_drawer.forward(260)
track_drawer.penup()

# Player turtles
player_one = turtle.Turtle()
player_one.color("#77dd77")  # Green
player_one.shape("turtle")
player_one.shapesize(2.0, 2.0, 2)
player_one.penup()
player_one.goto(start_x, lanes[0])

player_two = turtle.Turtle()
player_two.color("#779ecb")  # Blue
player_two.shape("turtle")
player_two.shapesize(2.0, 2.0, 2)
player_two.penup()
player_two.goto(start_x, lanes[1])

# Name labels
label = turtle.Turtle()
label.hideturtle()
label.penup()
label.goto(start_x - 70, lanes[0])
label.color("#77dd77")
label.write("Player 1", align="center", font=("Arial", 14, "bold"))
label.goto(start_x - 70, lanes[1])
label.color("#779ecb")
label.write("Player 2", align="center", font=("Arial", 14, "bold"))

# Die
die = [1, 2, 3, 4, 5, 6]

# Main Game loop
for i in range(20):
    # Player One's turn
    input("Player One: Press 'Enter' to roll the die ")
    die_outcome = random.choice(die)
    print("Player One rolled:", die_outcome)
    player_one.forward(20 * die_outcome)
    if player_one.xcor() >= finish_x:
        print("Player One Wins!")
        player_one.turtlesize(2.5)
        player_one.right(360)
        break

    # Player Two's turn
    input("Player Two: Press 'Enter' to roll the die ")
    die_outcome2 = random.choice(die)
    print("Player Two rolled:", die_outcome2)
    player_two.forward(20 * die_outcome2)
    if player_two.xcor() >= finish_x:
        print("Player Two Wins!")
        player_two.turtlesize(2.5)
        player_two.right(360)
        break
else:
    print("No one wins!")

turtle.done()