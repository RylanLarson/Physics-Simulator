from tkinter import *
import random

RADIUS = 0 #randomized inside of each ball creation
DELAY_MS = 16
TIME_STEP = DELAY_MS / 1000
GRAVITY = 2000
BOUNCE = 0.8  #randomized inside of each ball creation
MIN_BOUNCE_SPEED = 10
MASS = 0 #set depending on the size of the ball
potential_energy = 0


def onObjectClick(event):
    
    global RADIUS
    global MASS
    global potential_energy
    RADIUS = 20 * random.uniform(0.1, 2.0)
    MASS = RADIUS * 2
    potential_energy = MASS * GRAVITY * event.y
    
    print(MASS)
    print(RADIUS)
    ball = canvas.create_oval(event.x - RADIUS, event.y - 5, event.x + RADIUS, event.y + 5, fill="red")
    animate(ball, 0, 0)

def animate(ball, vx, vy):
    #Update the position based on the gravity * velocity
    print(RADIUS)
    vy += GRAVITY * TIME_STEP
    canvas.move(ball, vx * TIME_STEP, vy * TIME_STEP)
    left, top, right, bottom = canvas.coords(ball)
    width = canvas.winfo_width()
    height = canvas.winfo_height()
    resting = False

    #left and right walls
    if left < 0:
        canvas.move(ball, -left, 0)
        vx = -vx * BOUNCE
    elif right > width:
        canvas.move(ball, width - right, 0)
        vx = -vx * BOUNCE

    #top and bottom walls
    if top < 0:
        canvas.move(ball, 0, -top)
        vy = abs(vy) * BOUNCE
    elif bottom > height:
        canvas.move(ball, 0, height - bottom)
        vy = -abs(vy) * BOUNCE
        if abs(vy) < MIN_BOUNCE_SPEED:
            vy = 0
            resting = True

    if not (resting and vy == 0):
        canvas.after(DELAY_MS, animate, ball, vx, vy)

root = Tk() #instantiate the main window
root.geometry("1024x768") #set the size of the main window
root.title("Physics Engine") #set the title of the main window
root.config(background="black")
canvas = Canvas(root, width=1024, height=768, background="white", highlightthickness=0)
canvas.bind("<Button-1>", onObjectClick)
root.bind("<Escape>", lambda event: root.destroy())
canvas.pack()

root.mainloop() #place window on screen and listen for events



