import turtle

pen = turtle.Turtle()

pen.speed(5)

pen.color("black")

#* red
pen.fillcolor("red")

pen.begin_fill()

for i in range(4):
    pen.forward(100)
    pen.right(90)

pen.end_fill()


pen.penup()
pen.goto(150,0)
pen.pendown()

#* blue

pen.fillcolor("blue")

pen.begin_fill()

for i in range(4):
    pen.forward(100)
    pen.right(90)

pen.end_fill()


pen.penup()
pen.goto(0,0)
pen.pendown()

turtle.done()