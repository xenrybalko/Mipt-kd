import turtle

turtle.shape("turtle")

def draw_circle(step, turn):
    for i in range(72):
        turtle.forward(step)
        turn(5)

turtle.left(90)

step = 3
for i in range(6):
    draw_circle(step, turtle.left)   
    draw_circle(step, turtle.right)  
    step += 1

turtle.done()


