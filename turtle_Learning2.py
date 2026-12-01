import turtle

pen = turtle.Turtle()

screen = turtle.Screen()
screen.bgcolor("aqua")

pen.fillcolor("yellow")

pen.begin_fill()

for i in range(4):
    pen.forward(150)
    pen.left(90)

pen.end_fill()

turtle.done()