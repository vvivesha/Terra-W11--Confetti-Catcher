import random
import time

initial_load = 0
bagged = 0
level = 0

print("Happy New Year!")
print(".|.|.|.|.|.|.|.")
print(" ")
print(" ")
print("How do I play?")
print("--> Catch confetti with your bag/basket! Move the basket (left/right) to get as many as you can!")
print(" ")
print(" ")
print("Controls:")
print("--> Left and Right arrow keys on your keyboard :D")
print("--> Need a break? Press \"P\" (shift + p) or \"p\" (just p) to pause the game! (to resume, press \"R\"/\"r\")")

#features:
#add a live countdown/timer/clock feature until 2027?

c_color_1 = "blue"  #confetti outline
c_color_2 = "red"  #confetti fill
b_color_1 = "white"  #bag outline color
b_color_2 = "black"  #bag fill color

import turtle
screen = turtle.Screen()
screen.tracer(0)
screen.title("2027 Confetti Catcher Minigame")
screen.bgcolor("#243d4c") #Darker shade of cerulean

width = screen.window_width()
height = screen.window_height()
u_max = height / 2
d_max = u_max * -1
p_max = width / 2
n_max = p_max * -1
c_spawn = (0, u_max - 50)
b_spawn = (0, d_max + 50)
confetti_reps = (height - 50) / 5  #(how many times confetti will be shown falling until it hits basket-level)

b = turtle.Turtle()  #bag/basket-turtle
h = turtle.Turtle()  #hole-turtle  (bag/basket's opening part)
c = turtle.Turtle()  #confetti-turtle
t = turtle.Turtle()  #text-turtle

h.penup()
b.penup()
c.penup()
t.penup()
t.hideturtle()
h.hideturtle()
#b.showturtle()
b.hideturtle()
c.hideturtle()

def fps():
    screen.update()
    screen.ontimer(fps, 1000)

fps()

def confetti_colors():
    global c_color_1  
    global c_color_2
    colors_1 = ["#DE541E", "#F9DB6D", "#DB162F", "#97506f", "#B4869F"]  #orange, gold, pinkish red, purplish pink, faded pink
    colors_2 = ["#345995", "#FB4D3D", "#03CEA4", "#E40066", "#EAC435"]  #deep blue, red, minty blue, neon pink, goldish yellow
    c_color_1 = random.choice(colors_1)
    c_color_2 = random.choice(colors_2)

def b_colors():
    global b_color_1
    global b_color_2
    colors_1 = ["#3772FF", "#DF2935", "#FDCA40"]  #blue, red, golden-yellow
    colors_2 = ["#E6E8E6", "#080708"]  #dirty white, black]
    b_color_2 = random.choice(colors_1)
    b_color_1 = random.choice(colors_2)

def b_presets():
    global b_color_1
    global b_color_2
    global b_spawn
    b.hideturtle()
    b.penup()
    b_colors()
    b.color(b_color_1, b_color_2)
    b.shape("square")
    b.shapesize(stretch_wid = 1, stretch_len = 4, outline = 2)
    b.seth(0)
    b.left(90)
    b.goto(b_spawn)
    #b.goto(0, 0)

def h_presets():
    global initial_load
    h.hideturtle()
    h.penup()
    h.color("#3F3F37", "#12100E")  #faded black, deep black
    h.shape("circle")
    h.shapesize(stretch_wid = 2, stretch_len = 3, outline = 2)
    h.seth(0)
    h.left(90)
    h.goto(b.pos())
    initial_load += 1

def c_presets():
    global c_color_1
    global c_color_2
    global c_spawn
    c.shape("circle")
    c.shapesize(stretch_wid = 1, stretch_len = 1, outline = 2)
    c.penup()
    c.hideturtle()
    confetti_colors()
    c.color(c_color_1, c_color_2)
    c.goto(c_spawn)
    c.showturtle()

def c_fall():
    global confetti_reps
    c.backward(confetti_reps)

def c_spawner():
    global bagged
    c_presets()
    c.showturtle()
    c.seth(0)
    c.left(90)
    for falling in range(5):
        if bagged == 5:
            c_presets()
            game_launcher()
        screen.ontimer(c_fall, 1000)

def bagged_checker():
    global confetti
    global bagged
    if h.distance(c) < 2:
        bagged = Turtle
        confetti += 1

def right():
    b.showturtle()
    b.seth(0)
    b.forward(25)
    print("[SYS]: you moved right")

def left():
    b.showturtle()
    b.seth(0)
    b.backward(25)
    print("[SYS]: you moved left")

def space():
    h.penup()
    h.goto(b.pos())
    h.showturtle()
    bagged_checker()

def move_tut():
    print("You can move your basket horizontally")
    left()
    right()
    print(" ")
    print(" ")
    print("Make sure to press Spacebar in order to open up your bag/basket and collect confetti!")

def level_up():
    global level
    level += 1
    c_presets()
    b_presets()
    h_presets()
    if initial_load == 1:
        move_tut()

def game_launcher():
    global initial_load
    c_presets()
    b_presets()
    h_presets()
    c.showturtle()
    b.showturtle()
    h.showturtle()
    if initial_load == 1:
        level_up()
    else:
        level_up()

def t_clearer():
    t.clear()

def t_presets():
    t.color("#FDCA40", "#E6E8E6")  #same golden-yellow, same dirty-white
    t.goto(0, 100)
    t.write("2027 Confetti \nCatch Challenge!", align = "center", font = ("Impact", 20, "bold"))
    screen.ontimer(t_clearer, 3000)
    game_launcher()

t_presets()

screen.listen()
screen.onkey(left, "Left")
screen.onkey(right, "Right")
screen.onkey(space, "space")
screen.listen()

screen.mainloop()