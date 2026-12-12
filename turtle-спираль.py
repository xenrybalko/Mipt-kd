mport turtle

turtle.shape("turtle")

step = 0.05
for i in range(400):
    turtle.forward(step)
    turtle.left(5)
    step += 0.01

turtle.done()
