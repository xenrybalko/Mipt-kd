import turtle
import math

turtle.shape("turtle")

def draw_polygon(n, r):
    side = 2 * r * math.sin(math.pi / n)
    angle = 360 / n
    
    turtle.penup()
    turtle.forward(r)
    turtle.pendown()
    
    turtle.left(90 + angle / 2)
    for i in range(n):
        turtle.forward(side)
        turtle.left(angle)
    turtle.right(90 + angle / 2)
    
    turtle.penup()
    turtle.backward(r)
    turtle.pendown()

r = 25
for n in range(3, 13):
    draw_polygon(n, r)
    r += 15

turtle.done()



