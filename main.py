import random
import time

move_tutorial = False
initial_load = 0
bagged = 0
fps_bagged = 0
b_sky_stamp_time = False
level = 0
fps_level = 0
anti_glitch_level = 0
level_initial_run = 0
level_up_override = False
levelled_up_recently = False
c_down = False
run_through = 0
space_pressed = False

#just placeholders for the colors:
b_color_1_permanent = "white"
b_color_2_permanent = "white"
b_color_1 = "white"
b_color_2 = "white"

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
c_spawn_y = u_max - 50
b_spawn_y = d_max + 50
confetti_reps = (height - 100) / 5  #distnace of each of the 5 "reps" as confetti falls down*****.                #(how many times confetti will be shown falling until it hits basket-level)

#AI-code copy-pasted lines' START:
turtle.register_shape("basket.gif")
#b = turtle.Turtle(shape="basket.gif")
#AI-code copy-pasted lines' END ^^^

# b.penup()
# b.goto(50, b_spawn_y)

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
    global b_color_1_permanent
    global b_color_2_permanent
    global run_through
    run_through += 1
    colors_1 = ["#3772FF", "#DF2935", "#FDCA40"]  #blue, red, golden-yellow
    colors_2 = ["#E6E8E6", "#080708"]  #dirty white, black]
    b_color_2 = random.choice(colors_1)
    b_color_1 = random.choice(colors_2)
    if run_through == 1:
        b_color_1_permanent = b_color_1
        b_color_2_permanent = b_color_2

def b_presets():
    global b_color_1_permanent
    global b_color_2_permanent
    global b_spawn
    b.hideturtle()
    b.penup()
    b_colors()
    #b.color(b_color_1_permanent, b_color_2_permanent)
    #AI CODE 1 LINE COPY-pasted BELOW:
    b.shape("basket.gif")
    #AI CODE 1 line copy-pasted above ^^^
    #b.shape("square")
    #b.shapesize(stretch_wid = 1, stretch_len = 4, outline = 2)
    b.seth(0)
    b.left(90)
    b.goto(b_spawn)
    #b.goto(0, 0)

def h_presets():
    global initial_load
    global space_pressed
    h.hideturtle()
    h.penup()
    h.color("#3F3F37", "#12100E")  #faded black, deep black
    h.shape("circle")
    h.shapesize(stretch_wid = 2, stretch_len = 3, outline = 2)
    h.seth(0)
    h.left(90)
    if initial_load == True:
        space_pressed = False  #so only spacebar-pressing after the code reaches this function, aka ~after the text is all-gone-ish, will count towards toggling "space_pressed" True.
        h.goto(-500, -500)  #both negative just to "distinguish" what made h-turtle go away, in case that the use is ever needed
    if space_pressed == True:
        h.goto(b.pos())
        h.showturtle()
        space_pressed = False
    if space_pressed == False:
        h.goto(500, 500)  #just off of the screen or smth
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

def levelled_up_timer():
    global levelled_up_recently
    levelled_up_recently = False

def anti_level_glitch():
    global level
    global level_up_override
    global levelled_up_recently
    global anti_glitch_level
    if levelled_up_recently == True:
        screen.ontimer(levelled_up_timer, 2000)
        level_up_override = True
        anti_glitch_level = level
    return

def level_up():
    global level
    global levelled_up_recently
    global level_up_override
    global anti_glitch_level
    global level_initial_run
    global move_tutorial
    level_initial_run += 1
    if level_initial_run == 1:
        if move_tutorial != "complete":
            level_up_override = True
        if move_tutorial == "complete":
            level_up_override = False
    if initial_load == 1:
        move_tut()
    levelled_up_recently = True
    anti_level_glitch()
    if level_up_override == True:
        if anti_glitch_level != level:
            print("whoops, you\'re going too fast! *That\'s a bit sus, so you\'ll have to redo this level. Sorry!")
        if anti_glitch_level == level:
            level_up_override = False
    if level_up_override == False:
        print("You levelled up!!!!!! yayayyay")
        level += 1
    c_presets()
    b_presets()
    h_presets()
    fps()

def bagged_checker():
    #global confetti
    global bagged
    global timer_time
    if h.distance(c) < 2:
        bagged += 1
        print("You bagged a confetti!")
        timer_time = 3
        c.goto(c_spawn)  #..??
        screen.ontimer(fps, 1000)  #?? naming error or nah..?
        #confetti += 1

def b_sky_stamp():
    global b_sky_stamp_time
    global b_color_1_permanent
    global b_color_2_permanent
    if b_sky_stamp_time == True:
        b.color("#243d4c", "#243d4c")  #same color as bgcolor's color!!
        b.stamp()
        b.color(b_color_1_permanent, b_color_2_permanent)
        b_sky_stamp_time = False

def fps():
    global level
    global fps_level
    global bagged
    global fps_bagged
    global b_sky_stamp_time
    global timer_time
    screen.update()
    bagged_checker()
    if timer_time != 0:
        screen.ontimer(level_up, timer_time)
        timer_time = 0
    if bagged != fps_bagged:
        b_sky_stamp_time = True
        fps_bagged = bagged
        #c_bagged()
        print("< Move your basket/bag! >")
        screen.update()
        b_sky_stamp()
    if level != fps_level:
        fps_level = level
        c.clear()
        level_stuff()  #?? naming error..?
        screen.update()
    screen.ontimer(fps, 1000)

fps()

def t_clearer():
    t.clear()

def c_fall():
    global confetti_reps
    global c_down
    c_down = True
    c.showturtle()
    screen.update()
    c.speed(1)
    screen.update()
    c.backward(confetti_reps)
    screen.update()

def c_spawner():
    global bagged
    global c_down
    c_presets()
    c.showturtle()
    c.seth(0)
    c.left(90)
    print("Confetti is falling!!")
    for falling in range(5):
        if bagged == 5:
            c_presets()
            game_launcher()
        if c.distance(c.xcor(), b_spawn_y) == 0:
            if level == 1:
                c.clear()
            if level == 2:
                c.goto(c_spawn)
                quantity = random.randint(3, 8)
                for amount in range(quantity):
                    confetti_rand_x = random.randint(-200, 200)
                    c_presets()
                    c.goto(confetti_rand_x, c_spawn_y)
                    c.stamp()
        # for c_falling in range(5):
        screen.ontimer(c_fall, 1000)
    print("Catch the confetti!")
    c_down = False

def right():
    global c_down
    global b_sky_stamp_time
    if b_sky_stamp_time == True:
        b_sky_stamp()
    if c_down == True:
        c.showturtle()
    b.showturtle()
    b.seth(0)
    b.forward(25)
    h.goto(b.pos())
    print("[SYS]: you moved right")
    screen.update()

def left():
    global c_down
    global b_sky_stamp_time
    if b_sky_stamp_time == True:
        b_sky_stamp()
    if c_down == True:
        c.showturtle()
    c.showturtle()
    b.showturtle()
    b.seth(0)
    b.backward(25)
    h.goto(b.pos())
    print("[SYS]: you moved left")
    screen.update()

def h_gone():
    global space_pressed
    if space_pressed == True:
        space_pressed = False
        h.goto(500, 500)  #faaar far away hopefully

def space():
    global c_down
    global b_sky_stamp_time
    global space_pressed
    space_pressed = True
    if b_sky_stamp_time == True:
        b_sky_stamp()
    if c_down == True:
        c.showturtle()
    h.penup()
    h.goto(b.pos())
    h.showturtle()
    bagged_checker()
    screen.ontimer(h_gone, 3000)
    screen.update()

def move_tut():
    global move_tutorial
    print("You can move your basket horizontally")
    left()
    right()
    print(" ")
    print(" ")
    print("Make sure to press Spacebar in order to open up your bag/basket and collect confetti!")
    move_tutorial = True

def level_stuff():
    global level
    global fps_level
    t.penup()
    t.hideturtle()
    t.goto(0, 0)
    t.color("#71B48D", "#86CB92")  #darker mint-green, lighter mint-green
    t.write("LEVEL " + str(level), align = "center", font = ("Impact", 20, "italic"))
    screen.ontimer(t_clearer, 2000)
    c_spawner()



def game_launcher():
    global initial_load
    initial_load += 1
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

def t_presets():
    t.color("#FDCA40", "#E6E8E6")  #same golden-yellow, same dirty-white
    t.goto(0, 100)
    t.write("2027 Confetti \nCatch Challenge!", align = "center", font = ("Impact", 20, "bold"))
    screen.ontimer(t_clearer, 3000)
    game_launcher()

screen.ontimer(t_presets, 3000)

screen.listen()
screen.onkey(left, "Left")
screen.onkey(right, "Right")
screen.onkey(space, "space")
screen.listen()

screen.mainloop()