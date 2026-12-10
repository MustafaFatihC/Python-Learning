#* Fraktal tree 

import turtle


screen = turtle.Screen()
screen.bgcolor("white")
screen.setup(width=1000,height=750)

pen = turtle.Turtle()
pen.pensize(3)
pen.pencolor("aqua")



def draw_tree(uzunluk):
    if uzunluk<10:
        return

    pen.forward(uzunluk)

    pen.left(30)
    draw_tree(uzunluk * 0.7)

    pen.right(60)
    draw_tree(uzunluk * 0.7)

    pen.left(30)
    pen.backward(uzunluk)


draw_tree(100)

pen.hideturtle()
    


turtle.done()