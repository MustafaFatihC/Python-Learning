import turtle 


#* Ekran oluşturma
# screen = turtle.Screen()

 # * Kaplumgağa 
# pen = turtle.Turtle()

 # * ileri
# pen.forward(150)
# # pen.circle(50)
# pen.forward(100)
# pen.left(50)



# turtle.done()


#! pen.penup()       # Kalemi kaldır
#! pen.pendown()     # Kalemi indir
#! pen.goto(100, 50) # Belirli koordinata git
#! pen.home()        # Başlangıç noktasına dön
#! pen.clear()       # Çizimleri temizle
#! pen.reset()       # Çizimleri ve ayarları sıfırla


#! Şekil çizme alıştırması

screen = turtle.Screen()
pen = turtle.Turtle()

pen.color("red")
pen.pensize(5)

# pen.fillcolor("blue")

# for i in range(8):
#     pen.forward(100)
#     pen.left(45)

# pen.write("hello")


#* Üçgen

for i in range(3):
    pen.forward(100)
    pen.left(120)
turtle.done()