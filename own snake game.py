import turtle
import time
import random

skren = turtle.Screen()
skren.title("Own Snake Game")
skren.bgcolor("black")
skren.setup(width=600, height=600)
skren.tracer(0)

snik = turtle.Turtle()
snik.speed(0)
snik.shape("square")
snik.color("darkgreen")
snik.penup()
snik.goto(0, 0)
snik.direction = "stop"

fudNgSnik = turtle.Turtle()
fudNgSnik.speed(0)
fudNgSnik.shape("circle")
fudNgSnik.color("orange")
fudNgSnik.penup()
fudNgSnik.goto(0, 100)

seg = []
iskor = 0
delay = 0.1

skor = turtle.Turtle()
skor.speed(0)
skor.color("white")
skor.penup()
skor.hideturtle()
skor.goto(-260, 260)
skor.write("Score: 0", align="left", font=("Courier", 15, "normal"))

prapause = turtle.Turtle()
prapause.speed(0)
prapause.color("white")
prapause.penup()
prapause.hideturtle()
prapause.goto(260, 270)
prapause.write("P = Pause", align="right", font=("Courier", 15, "normal"))

talo = turtle.Turtle()
talo.hideturtle()
talo.color("white")
talo.penup()
talo.goto(0, 0)
bastagameover = False

intro = turtle.Turtle()
intro.hideturtle()
intro.color("white")
intro.penup()
intro.goto(0, 0)
intro.write("Press SPACE to Start", align="center", font=("Courier", 24, "bold"))

game_started = False
paused = False

def update_skor():
    skor.clear()
    skor.write(f"Score: {iskor}", align="left", font=("Courier", 15, "normal"))

def game_over():
    global iskor, bastagameover

    bastagameover = True

    talo.clear()
    talo.write("GAME OVER", align="center", font=("Courier", 40, "bold"))
    time.sleep(1)
    talo.goto(0, -50)
    talo.write("Press R to Restart", align="center", font=("Courier", 20, "normal"))

    snik.goto(0, 0)
    snik.direction = "stop"

    for s in seg:
        s.goto(1000, 1000)
    seg.clear()

    iskor = 0
    update_skor()

def restart_game():
    global bastagameover, game_started, paused
    bastagameover = False
    paused = False
    talo.clear()
    game_started = True

def pataas():
    if snik.direction != "down":
        snik.direction = "up"

def pababa():
    if snik.direction != "up":
        snik.direction = "down"

def pakaliwa():
    if snik.direction != "right":
        snik.direction = "left"

def pakanan():
    if snik.direction != "left":
        snik.direction = "right"

def pangpause():
    global paused
    paused = not paused

def start_game():
    global game_started
    game_started = True
    intro.clear()

def bastagalaw():
    if snik.direction == "up":
        snik.sety(snik.ycor() + 20)
    elif snik.direction == "down":
        snik.sety(snik.ycor() - 20)
    elif snik.direction == "left":
        snik.setx(snik.xcor() - 20)
    elif snik.direction == "right":
        snik.setx(snik.xcor() + 20)

# Keyboard bindings
skren.listen()
skren.onkeypress(pataas, "w")
skren.onkeypress(pababa, "s")
skren.onkeypress(pakaliwa, "a")
skren.onkeypress(pakanan, "d")
skren.onkeypress(pangpause, "p")
skren.onkeypress(start_game, "space")
skren.onkeypress(restart_game, "r")

# Wait for game to start
while not game_started:
    skren.update()

# Main game loop
while True:
    skren.update()

    if not paused and not bastagameover:
        if snik.xcor() > 290 or snik.xcor() < -290 or snik.ycor() > 290 or snik.ycor() < -290:
            game_over()
            continue

        if snik.distance(fudNgSnik) < 20:
            x = random.randint(-280, 280)
            y = random.randint(-280, 280)
            fudNgSnik.goto(x, y)

            new_seg = turtle.Turtle()
            new_seg.speed(0)
            new_seg.shape("square")
            new_seg.color("lightgreen")
            new_seg.penup()
            seg.append(new_seg)

            iskor += 10
            update_skor()

        for i in range(len(seg) - 1, 0, -1):
            x = seg[i - 1].xcor()
            y = seg[i - 1].ycor()
            seg[i].goto(x, y)

        if len(seg) > 0:
            seg[0].goto(snik.xcor(), snik.ycor())

        bastagalaw()

        for s in seg:
            if s.distance(snik) < 20:
                game_over()
                break

    time.sleep(delay)
