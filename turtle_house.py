# CMP 131 — Turtle Graphics Project 3
# Team name:
# Group members:
# Date:
# House name and theme:
#
# FILL IN THE BLANKS
# Replace EVERY ____ with a value, variable, or function name.
# For colors, replace ____ with a color name IN QUOTES.
# Example of a quoted color: "purple"
# This starter is intentionally incomplete. Fill the blanks before running.
# Keep the indentation. Read the assignment for sizes, angles, and positions.

import turtle


# Draw a filled square using the supplied size and color.
def draw_house(size, color):
    turtle.color(color)              # Which parameter holds the color?
    turtle.begin_fill()

    for side in range(4):       # How many sides does a square have?
        turtle.forward(size)       # Which parameter holds the side length?
        turtle.left(90)          # How far should a square turn?

    turtle.end_fill()


# Draw a filled triangle using the supplied size and color.
def draw_roof(size, color):
    turtle.color(color)
    turtle.begin_fill()

    for side in range(3):       # How many sides does a triangle have?
        turtle.forward(size)
        turtle.left(120)          # Use the outside turning angle.

    turtle.end_fill()


# STAGE 1 — Choose your team's colors.
wall_color = "lightblue"
roof_color = "red"
turtle.bgcolor("lightgreen")
turtle.speed(3)

# STAGE 2 — Move to the bottom-left corner and draw the walls.
turtle.penup()
turtle.goto(-100, -100)
turtle.setheading(0)
turtle.pendown()
draw_house(200, wall_color)            # Side length, then the wall color variable.

# STAGE 3 — Move to the top-left corner and draw the roof.
turtle.penup()
turtle.goto(-100, 100)             # top-left = bottom y (-100) + size (200)
turtle.setheading(0)
turtle.pendown()
draw_roof(200, roof_color)
# STAGE 4 — Add one creative detail here.
# Choose a house name, sun, or door. Lift the pen before repositioning.
# Write your own commands below; do not add another function.
turtle.penup()
turtle.goto(-25, -100)
turtle.setheading(0)
turtle.pendown()
turtle.color("brown")
turtle.begin_fill()
for side in range(2):
    turtle.forward(50)    # door width
    turtle.left(90)
    turtle.forward(90)    # door height
    turtle.left(90)
turtle.end_fill()

# Keep these final commands at the end.
turtle.hideturtle()
turtle.done()

