import turtle

pen = turtle.Turtle()

pen.speed(5)

#* aqua 

pen.fillcolor("aqua")
pen.color("aqua")

pen.begin_fill()

for i in range(4):
    pen.forward(100)
    pen.left(90)

pen.end_fill()

pen.penup()
pen.goto(250,0)
pen.pendown()

#! red
pen.fillcolor("red")
pen.color("red")

pen.begin_fill()
for i in range(3):
    pen.right(120)
    pen.forward(100)
pen.end_fill()

pen.penup()
pen.goto(0,0)
pen.pendown()

pen.right(180)

#* green


pen.penup()
pen.goto(-100,0)
pen.pendown()

pen.color("green")
pen.fillcolor("green")

pen.begin_fill()

for i in range(6):
    pen.forward(100)
    pen.left(60)

pen.end_fill()
turtle.done()
