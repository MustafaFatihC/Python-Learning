import turtle
import random

# x = random.randint(-200,200)
# y = random.randint(-200,200)

# print(f"\nx:{x} \ny:{y}")


screen = turtle.Screen()
screen.title("Hedef Yakalama Oyunu")
screen.bgcolor("white")
screen.setup(width=600, height=600)

target = turtle.Turtle()
target.shape("circle")
target.color("red")
target.penup()
target.speed(0)

score = 0

score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.penup()
score_pen.goto(-250, 250)

def update_score():
    score_pen.clear()
    score_pen.write(f"Puan: {score}", font=("Arial", 18, "bold"))

def move_target():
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

turtle.done()

turtle.done()