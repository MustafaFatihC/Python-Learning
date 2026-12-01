import turtle
import random

pen = turtle.Turtle()

pen.speed(30)

colors = ["red", "blue", "green", "purple", "orange", "cyan"]

sides = int(input("Kenar sayısını giriniz:"))
length = int(input("Kenar uzunluğu:"))
shape_count =int(input("Şekil sayısı:"))
angle = 360 / sides
rotation = 360 / shape_count
for i in range(shape_count):
    pen.color(random.choice(colors))
    for j in range(sides):
        pen.forward(length)
        pen.right(angle)

    pen.right(rotation)

turtle.done()