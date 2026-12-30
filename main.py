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
screen.bgcolor("#243d4c") #Darker shade of cerulean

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

def h_presets():
    h.color("#3F3F37", "#12100E")  #faded black, deep black
    h.shape("circle")
    h.shapesize(stretch_wid = 3, stretch_len = 2, outline = 2)
    h.seth(0)
    h.left(90)
    h.goto(b.pos())

def b_presets():
    global b_color_1
    global b_color_2
    b_colors()
    b.color(b_color_1, b_color_2)
    b.shape("square")
    b.shapesize(stretch_wid = 5, stretch_len = 4, outline = 2)
    b.seth(0)
    b.left(90)

def c_presets():
    global c_color_1
    global c_color_2
    confetti_colors()
    c.color(c_color_1, c_color_2)

def game_launcher():
    #c_presets()
    b_presets()
    h_presets()

def t_clearer():
    t.clear()

def t_presets():
    t.color("#E6E8E6", "#FDCA40")  #same dirty-white, same golden-yellow
    t.goto(0, 100)
    t.write("2027 Confetti \nCatch Challenge!", align = "center", font = ("Impact", 20, "bold"))
    screen.ontimer(t_clearer, 3000)
    game_launcher()