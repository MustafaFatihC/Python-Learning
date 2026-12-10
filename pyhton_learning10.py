import turtle
import random


# x = random.randint(-200,200)
# y = random.randint(-200,200)

# print(f"\nx:{x} \ny:{y}")

colors = ["red", "blue", "green", "purple", "orange", "cyan"]

screen = turtle.Screen()

screen.title("Hedef Yakalama Oyunu")
screen.bgcolor("white")
screen.setup(width=600, height=600)

target = turtle.Turtle()
target.shape("circle")

target.penup()
target.speed(0)


score = 0

score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.penup()
score_pen.goto(-250, 250)

seconds = 5
close_Seconds = 3

def countdown():
    global seconds
    global close_Seconds

    score_pen.clear()

    if seconds > 0:
        score_pen.write(f"Süre: {seconds}", align="center")
        seconds -= 1
        screen.ontimer(countdown, 1000)
    else:
        score_pen.write("Süre doldu!", align="center")
        screen.ontimer(close_screen, 3000)

        

def close_screen():
    turtle.bye()

def update_score():
    score_pen.clear()
    score_pen.write(f"Puan: {score}", font=("Arial", 18, "bold"))

def move_target():

    target.color(random.choice(colors))
    x = random.randint(-250, 250)
    y = random.randint(-250, 250)
    target.goto(x, y)

def increase_score(x, y):
    global score
    
    score += 1
    update_score()
    move_target()


target.onclick(increase_score)

move_target()
update_score()
countdown()
turtle.done()

turtle.done()