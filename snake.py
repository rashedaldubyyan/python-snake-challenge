import turtle
import time
import random


DELAY = 0.1
score = 0 
high_score = 0
#الشاشه
wn = turtle.Screen()
wn.title("Snake Game")  
wn.bgcolor("#000087")
wn.setup(width=600, height=600)
wn.cv._rootwindow.resizable(False, False)
wn.tracer(0)

#الثعبان
h=turtle.Turtle()
h.speed(0)
h.shape("square")
h.color("white")
h.penup()
h.goto(0,0)
h.direction = "stop"


#الطعم
f=turtle.Turtle()
f.speed(0)  
f.shape("circle")
f.color("red")
f.penup()
f.goto(0,100)

text = turtle.Turtle()      
text.speed(0)
text.shape("square")
text.color("white") 
text.penup()
text.hideturtle()
text.goto(0, 250)
text.write("Score: 0  High Score: 0", align="center", font=("Courier", 24, "normal"))



def go_up():
    if h.direction != "down":
        h.direction = "up"
def go_down():
    if h.direction != "up":
        h.direction = "down"    
        
def go_left():
    if h.direction != "right":
        h.direction = "left"

def go_right():
    if h.direction != "left":
        h.direction = "right"


def move():
    if h.direction == "up":
        y = h.ycor()
        h.sety(y + 20)
    if h.direction == "down":
        y = h.ycor()
        h.sety(y - 20)
    if h.direction == "left":
        x = h.xcor()
        h.setx(x - 20)
    if h.direction == "right":
        x = h.xcor()
        h.setx(x + 20)



 #التحكم
wn.listen()
wn.onkeypress(go_up, "Up")          
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")  
wn.onkeypress(go_right, "Right")

segments = []



while True:     
    wn.update() 
    if h.xcor()>290 or h.xcor()<-290 or h.ycor()>290 or h.ycor()<-290:
        time.sleep(1)
        h.goto(0,0)
        h.direction = "stop"
        for segment in segments:
            segment.goto(1000, 1000)
        segments.clear()
        score = 0
        text.clear()
        text.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
    if h.distance(f) < 20:
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        f.goto(x,y)
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)
        score += 10
        if score > high_score:
            high_score = score
        text.clear()
        text.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
    for index in range(len(segments)-1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)
    if len(segments) > 0:
        x = h.xcor()
        y = h.ycor()
        segments[0].goto(x,y)
    move() 
    for segment in segments:
        if segment.distance(h) < 20:
            time.sleep(1)
            h.goto(0,0)
            h.direction = "stop"
            for segment in segments:
                segment.goto(1000, 1000)
            segments.clear()
            score = 0
            text.clear()
            text.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
    time.sleep(DELAY)