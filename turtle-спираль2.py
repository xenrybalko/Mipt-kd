mport turtle

turtle.shape("turtle")

side = 10
for i in range(20):
    turtle.forward(side)
    turtle.left(90)
    side += 5

turtle.done()
