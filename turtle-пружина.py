import turtle

turtle.shape("turtle")

def draw_arc(step):
    for i in range(36):
        turtle.forward(step)
        turtle.right(5)

turtle.left(90)

for i in range(4):
    draw_arc(4) 
    draw_arc(1)  

draw_arc(4)     

turtle.done()



