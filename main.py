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
confetti_reps = (height - 100) / 5  #(how many times confetti will be shown falling until it hits basket-level)

b = turtle.Turtle()  #bag/basket-turtle
h = turtle.Turtle()  #hole-turtle  (bag/basket's opening part)
c = turtle.Turtle()  #confetti-turtle
t = turtle.Turtle()  #text-turtle

t.hideturtle()
h.hideturtle()
b.hideturtle()
c.hideturtle()

def confetti_colors():
    global c_color_1  
    global c_color_2
    c_color_1 = random.choice("#DE541E", "#F9DB6D", "#DB162F", "#97506f", "#B4869F")  #orange, gold, pinkish red, purplish pink, faded pink
    c_color_2 = random.choice("#345995", "#FB4D3D", "#03CEA4", "#E40066", "#EAC435")  #deep blue, red, minty blue, neon pink, goldish yellow

def b_colors():
    global b_color_1
    global b_color_2
    b_color_2 = random.choice("#3772FF", "#DF2935", "#FDCA40")  #blue, red, golden-yellow
    b_color_1 = random.choice("#E6E8E6", "#080708")  #dirty white, black

def b_presets():
    global b_color_1
    global b_color_2
    global b_spawn
    b_colors()
    b.color(b_color_1, b_color_2)
    b.shape("square")
    b.shapesize(stretch_wid = 5, stretch_len = 4, outline = 2)
    b.seth(0)
    b.left(90)
    b.goto(b_spawn)

def h_presets():
    global initial_load
    h.color("#3F3F37", "#12100E")  #faded black, deep black
    h.shape("circle")
    h.shapesize(stretch_wid = 3, stretch_len = 2, outline = 2)
    h.seth(0)
    h.left(90)
    h.goto(b.pos())
    initial_load += 1

def c_presets():
    global c_color_1
    global c_color_2
    global c_spawn
    confetti_colors()
    c.color(c_color_1, c_color_2)
    c.goto(c_spawn)

def game_launcher():
    global initial_load
    c_presets()
    b_presets()
    h_presets()
    if initial_load == 1:
        return

def t_clearer():
    t.clear()

def t_presets():
    t.color("#E6E8E6", "#FDCA40")  #same dirty-white, same golden-yellow
    t.goto(0, 100)
    t.write("2027 Confetti \nCatch Challenge!", align = "center", font = ("Impact", 20, "bold"))
    screen.ontimer(t_clearer, 3000)
    game_launcher()

t_presets()

def bagged_checker():
    global confetti
    global bagged
    if h.distance(c) < 2:
        bagged = Turtle
        confetti += 1

def left():
    b.seth(0)
    b.forward(25)
    print("[SYS]: you moved left")

def right():
    b.seth(0)
    b.backward(25)
    print("[SYS]: you moved right")

def space():
    h.penup()
    h.goto(b.pos())
    h.showturtle()
    bagged_checker()

def move_tut():
    left()
    right()
    print(" ")
    print(" ")
    print("Make sure to press Spacebar in order to open up your bag/basket and collect confetti!")

screen.listen()
screen.onkey(left, "Left")
screen.onkey(right, "Right")
screen.onkey(space, "Space")
screen.listen()

if initial_load == 1:
    move_tut()

screen.mainloop()