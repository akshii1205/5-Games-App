import turtle
import random

# Rainbow background
colours = [
    '#801ED0','#962CE4','#912CE2', '#7C21D4','#731FCF',
    '#6113C1','#4005AD','#2B049F', '#28039E','#060390',
    '#00038E','#001C9A','#0033A8', '#014AB3','#0094DE',
    '#00C8F9','#01E7CD','#01CE8B', '#01B750','#07B635',
    '#20BD26','#7CE413','#9CEE0D', '#DFFC02','#F2FB00',
    '#FEED01','#FFAF02','#FF9501', '#FE5500','#FF2404',
    '#FE0700', '#FF0100'
]

wn = turtle.Screen()
wn.bgcolor('black')
wn.title("Rainbow Collector Game")
wn.setup(width=600, height=600)

# Draw rainbow
skk = turtle.Turtle()
skk.speed(0)
skk.width(1.5)
skk.hideturtle()
skk.left(90)
x = 0
a = 100
b = 45
while x < len(colours):
    skk.color(colours[x])
    skk.penup()
    skk.setpos(b, 0)
    skk.pendown()
    skk.circle(a, 180, 4000)
    skk.right(180)
    x += 1
    b += 1.5
    a += 1.5

# Player "cloud" (simple white circle)
player = turtle.Turtle()
player.shape("circle")
player.color("white")
player.shapesize(2.5, 2.5)  # Make it look more like a cloud
player.penup()
player.goto(0, -200)
player.setheading(90)

# Score display
score = 0
score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.color("white")
score_writer.goto(-280, 260)
score_writer.write(f"Score: {score}", font=("Arial", 16, "bold"))

# Falling star
star = turtle.Turtle()
star.shape("circle")
star.color("yellow")
star.penup()
star.goto(random.randint(-250, 250), 250)
star.speed(0)

game_over = False

def move_left():
    if not game_over:
        x = player.xcor()
        if x > -270:
            player.setx(x - 30)

def move_right():
    if not game_over:
        x = player.xcor()
        if x < 270:
            player.setx(x + 30)

def reset_star():
    star.goto(random.randint(-250, 250), 250)

def update_score():
    score_writer.clear()
    score_writer.write(f"Score: {score}", font=("Arial", 16, "bold"))

def end_game():
    global game_over
    game_over = True
    star.hideturtle()
    player.hideturtle()
    score_writer.goto(0, 0)
    score_writer.color("red")
    score_writer.write("Game Over!", align="center", font=("Arial", 32, "bold"))
    score_writer.goto(0, -40)
    score_writer.color("white")
    score_writer.write(f"Final Score: {score}", align="center", font=("Arial", 20, "bold"))

# Keyboard bindings
wn.listen()
wn.onkeypress(move_left, "Left")
wn.onkeypress(move_right, "Right")

# Main game loop
def game_loop():
    global score
    if game_over:
        return
    y = star.ycor()
    star.sety(y - 10)
    # Check for collision
    if star.distance(player) < 35:
        score += 1
        update_score()
        reset_star()
    # If star falls below screen, end game
    elif star.ycor() < -280:
        end_game()
        return
    wn.ontimer(game_loop, 50)

game_loop()
wn.mainloop()