import turtle

turtle.shape("turtle")
turtle.color("blue")
turtle.width(3)

digits = {
    '0': [(0, 0, False), (30, 0, True), (30, -60, True), (0, -60, True), (0, 0, True)],
    '1': [(0, -30, False), (30, 0, True), (30, -60, True)],
    '4': [(0, 0, False), (0, -30, True), (30, -30, True), (30, 0, False), (30, -60, True)],
    '7': [(0, 0, False), (30, 0, True), (0, -30, True), (0, -60, True)]
}

def draw_digit(digit, x0, y0):
    for dx, dy, pen in digits[digit]:
        if pen:
            turtle.pendown()
        else:
            turtle.penup()
        turtle.goto(x0 + dx, y0 + dy)

index = "141700"
start_x = -150
start_y = 30

for ch in index:
    draw_digit(ch, start_x, start_y)
    start_x += 50 

turtle.penup()
turtle.done()



