import turtle

import random

pen = turtle.Turtle()
for i in range(1,5):
    # print(i)
    pen.pensize(random.randint(1,5))
    color = ["red", "blue","purple"]
    pen.color(random.choice(color))
    pen.forward(100)
    pen.right(90)

turtle.done()