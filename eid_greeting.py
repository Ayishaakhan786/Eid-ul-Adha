import turtle
import math
import random

# ==========================================
# SCREEN SETUP (Scaled for Laptop Displays)
# ==========================================
screen = turtle.Screen()
screen.bgcolor("#121124")  # Deep dark night-sky blue

# Reduced physical window size to 600x600 so it fits comfortably on your monitor
screen.setup(width=600, height=600)

# Keeps a clean virtual coordinate grid mapping from -400 to 400
screen.setworldcoordinates(-400, -400, 400, 400)

screen.title("Eid-Adha Mubarak")
screen.tracer(0)  # Off for instant rendering

# Turtle for background/stars
bg_t = turtle.Turtle()
bg_t.hideturtle()
bg_t.penup()

# ==========================================
# 1. DRAW BACKGROUND STARS
# ==========================================
for _ in range(120):
    bg_t.goto(random.randint(-380, 380), random.randint(-250, 380))
    bg_t.color(random.choice(["#ffffff", "#fffcee", "#ffd700"]))
    bg_t.dot(random.uniform(1, 2.5))

# ==========================================
# 2. DRAW FESTIVE DECORATIONS (FLAGS)
# ==========================================
def draw_decorations():
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    
    flag_colors = ["#ff3366", "#33cc66", "#3399ff", "#ffcc00", "#ff66cc", "#9933ff"]
    
    # Left string of flags (Brought down from 380 to 350 to avoid top cutoff)
    t.penup()
    t.goto(-400, 350)
    t.pendown()
    t.color("#ffffff")
    t.pensize(2)
    t.goto(-80, 200)
    
    for i in range(10):
        x = -400 + (320 / 10) * i
        y = 350 - (150 / 10) * i
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.fillcolor(random.choice(flag_colors))
        t.begin_fill()
        t.goto(x + 12, y - 22)
        t.goto(x + 24, y - 5)
        t.goto(x, y)
        t.end_fill()

    # Right string of flags
    t.penup()
    t.goto(400, 350)
    t.pendown()
    t.color("#ffffff")
    t.goto(80, 200)
    
    for i in range(10):
        x = 400 - (320 / 10) * i
        y = 350 - (150 / 10) * i
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.fillcolor(random.choice(flag_colors))
        t.begin_fill()
        t.goto(x - 12, y - 22)
        t.goto(x - 24, y - 5)
        t.goto(x, y)
        t.end_fill()

draw_decorations()

# ==========================================
# 3. DRAW EID-ADHA TEXT (Shifted slightly down)
# ==========================================
text_t = turtle.Turtle()
text_t.hideturtle()
text_t.penup()
text_t.color("#ffcc00")  # Gold Color

text_t.goto(0, 90)
text_t.write("Eid-Adha", align="center", font=("Arial", 32, "bold"))
text_t.goto(0, 30)
text_t.write("Mubarak", align="center", font=("Arial", 32, "bold"))

# ==========================================
# 4. DRAW THE SHEEP (Shifted Upwards)
# ==========================================
def draw_complete_sheep(cx, cy, s):
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    
    # --- Legs ---
    t.pensize(10 * s)
    t.color("#ffffff")
    leg_positions = [(-25, -100), (-8, -100), (8, -100), (25, -100)]
    for pos in leg_positions:
        t.penup()
        t.goto(cx + pos[0]*s, cy + pos[1]*s)
        t.pendown()
        t.goto(cx + pos[0]*s, cy - 150*s)
        
    # --- Fluffy Body ---
    t.pensize(1)
    body_clusters = [
        (-50, -50, 45), (50, -50, 45), (0, -50, 55),
        (-35, 0, 50), (35, 0, 50), (0, 10, 60),
        (-60, -15, 40), (60, -15, 40)
    ]
    
    for (bx, by, r) in body_clusters:
        t.penup()
        t.goto(cx + bx*s, cy + (by - r)*s)
        t.pendown()
        t.color("#ffffff")
        t.fillcolor("#ffffff")
        t.begin_fill()
        t.circle(r * s)
        t.end_fill()

    # --- Head / Face ---
    t.penup()
    t.goto(cx + 50*s, cy - 40*s)
    t.pendown()
    t.color("#fcd7a1")
    t.fillcolor("#fcd7a1")
    t.begin_fill()
    t.circle(35 * s)
    t.end_fill()

    # --- Ears ---
    # Left Ear
    t.penup()
    t.goto(cx + 20*s, cy - 10*s)
    t.setheading(160)
    t.begin_fill()
    for _ in range(2):
        t.circle(22*s, 90)
        t.circle(8*s, 90)
    t.end_fill()
    
    # Right Ear
    t.penup()
    t.goto(cx + 80*s, cy - 10*s)
    t.setheading(20)
    t.begin_fill()
    for _ in range(2):
        t.circle(22*s, 90)
        t.circle(8*s, 90)
    t.end_fill()

    # --- Eyes ---
    t.color("#000000")
    t.fillcolor("#000000")
    # Left Eye
    t.penup()
    t.goto(cx + 38*s, cy - 15*s)
    t.begin_fill()
    t.circle(4 * s)
    t.end_fill()
    # Right Eye
    t.penup()
    t.goto(cx + 55*s, cy - 15*s)
    t.begin_fill()
    t.circle(4 * s)
    t.end_fill()

    # --- Rosy Cheeks ---
    t.color("#ff9999")
    t.fillcolor("#ff9999")
    # Left Cheek
    t.penup()
    t.goto(cx + 30*s, cy - 28*s)
    t.begin_fill()
    t.circle(5 * s)
    t.end_fill()
    # Right Cheek
    t.penup()
    t.goto(cx + 65*s, cy - 28*s)
    t.begin_fill()
    t.circle(5 * s)
    t.end_fill()

    # --- Mouth ---
    t.penup()
    t.goto(cx + 47*s, cy - 25*s)
    t.color("#000000")
    t.pendown()
    t.pensize(2 * s)
    t.setheading(-60)
    t.circle(4 * s, 120)

    # --- Hair Puff ---
    t.pensize(1)
    t.color("#ffffff")
    t.fillcolor("#ffffff")
    hair_clusters = [(38, 5, 12), (50, 12, 15), (62, 5, 12)]
    for (hx, hy, hr) in hair_clusters:
        t.penup()
        t.goto(cx + hx*s, cy + (hy - hr)*s)
        t.pendown()
        t.begin_fill()
        t.circle(hr * s)
        t.end_fill()

# Moved cy from -70 up to -40 so the legs are completely safe from the bottom edge
draw_complete_sheep(-25, -40, 0.95)

# ==========================================
# RENDER
# ==========================================
screen.update()
screen.exitonclick()