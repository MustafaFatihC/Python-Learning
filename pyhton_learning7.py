import turtle

pen = turtle.Turtle()

def ileri():
    pen.forward(50)

def sağ():
    pen.right(90)

def sol():
    pen.left(90)


screen = turtle.Screen()

screen.listen()


screen.onkey(ileri ,"Forward")
screen.onkey(sağ , "Right")
screen.onkey(sol , "Left")

turtle.done()

