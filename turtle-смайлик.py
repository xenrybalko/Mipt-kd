import turtle

turtle.shape("turtle")

def draw_circle(step):
    for i in range(72):
        turtle.forward(step)
        turtle.left(5)

def draw_arc(step):
    for i in range(36):
        turtle.forward(step)
        turtle.right(5)

turtle.penup()
turtle.goto(0, -100)
turtle.pendown()
turtle.color("black")
turtle.begin_fill()
draw_circle(8.7)
turtle.color("yellow")
turtle.end_fill()

turtle.penup()
turtle.goto(-35, 30)
turtle.pendown()
turtle.color("blue")
turtle.begin_fill()
draw_circle(1.3)
turtle.end_fill()

turtle.penup()
turtle.goto(35, 30)
turtle.pendown()
turtle.begin_fill()
draw_circle(1.3)
turtle.end_fill()

turtle.penup()
turtle.goto(0, 15)
turtle.pendown()
turtle.color("black")
turtle.width(6)
turtle.right(90)
turtle.forward(30)

turtle.penup()
turtle.goto(45, -25)
turtle.pendown()
turtle.color("red")
turtle.width(6)
draw_arc(4)

turtle.done()


