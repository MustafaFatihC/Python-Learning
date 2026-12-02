import turtle

pen = turtle.Turtle()

pen.speed(0)

def ciz(x,y):
    pen.penup()
    pen.goto(x,y)
    pen.pendown()
    pen.dot(10,"red")

screen = turtle.Screen()
screen.onclick(ciz)


turtle.done()