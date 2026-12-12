import turtle

turtle.shape("turtle")

n = int(input())
angle = 360 / n

for i in range(n):
    turtle.forward(80)
    turtle.stamp()
    turtle.backward(80)
    turtle.left(angle)

turtle.done()
