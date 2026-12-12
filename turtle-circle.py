import turtle

turtle.shape("turtle")
turtle.width(3)
turtle.color("green")

# Повторяем 360 раз: шаг 2 пикселя и поворот на 1 градус
for i in range(360):
    turtle.forward(2)
    turtle.left(1)

turtle.done()

