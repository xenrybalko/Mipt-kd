from random import randint
import turtle

number_of_turtles = 15
steps_of_time_number = 10000

turtle.tracer(False)

box = turtle.Turtle()
box.penup()
box.goto(-200, -200)
box.pendown()
box.width(3)
for i in range(4):
    box.forward(400)
    box.left(90)
box.hideturtle()

pool = [turtle.Turtle(shape='circle') for i in range(number_of_turtles)]
for unit in pool:
    unit.penup()
    unit.speed(50)
    unit.goto(randint(-190, 190), randint(-190, 190))
    unit.left(randint(0, 360))  

for i in range(steps_of_time_number):
    for unit in pool:
        unit.forward(2)
        x, y = unit.pos()
        angle = unit.heading()
        
        # Отражение от правой или левой стенки сосуда
        if x >= 190 or x <= -190:
            unit.setheading(180 - angle)
        
        # Отражение от верхней или нижней стенки сосуда
        if y >= 190 or y <= -190:
            unit.setheading(-angle)
            
    turtle.update()

turtle.done()



