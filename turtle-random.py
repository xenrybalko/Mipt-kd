import turtle
from random import randint

turtle.shape("turtle")
turtle.color("red")

for i in range(100):
    turtle.forward(randint(10, 40))
    turtle.left(randint(0, 360))

turtle.done()
