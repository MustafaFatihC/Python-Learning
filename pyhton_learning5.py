import turtle 

pen = turtle.Turtle()

def draw_square():
    color = str(input("Please enter color:"))
    px = int(input("Please enter px:"))
    angle = int(input("Please enter turn degre:"))
    turning_time = int(input("How many time do yo wanna turn:"))
    pen.color(color)
    pen.fillcolor(color)

    pen.begin_fill()
    for i in range(turning_time):
        pen.forward(px)
        pen.right(angle)
    pen.end_fill()
draw_square()
turtle.done()