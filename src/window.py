from tkinter import *
import random

DELAY_MS = 16
TIME_STEP = DELAY_MS / 1000
GRAVITY = 2000
BOUNCE = 0.8  #randomized inside of each ball creation
MIN_BOUNCE_SPEED = 10
POTENTIAL_ENERGY = 0
VELOCITY = 0

class Ball:
    def __init__(self, shape, radius):
        self.shape = shape
        self.radius = radius
        self.vx = 0
        self.vy = 0
        self.resting = False
        self.mass = radius * 3  # mass proportional to volume

balls = []

def checkCollision(ball1, ball2):
    pass

def checkForWall():

    width = canvas.winfo_width()
    height = canvas.winfo_height()

    for ball in balls:
    
            if ball.resting:
                continue
    
            ball.vy += GRAVITY * TIME_STEP
            canvas.move(ball.shape, ball.vx * TIME_STEP, ball.vy * TIME_STEP)
            left, top, right, bottom = canvas.coords(ball.shape)
                        
            #left and right walls
            if left < 0:
                canvas.move(ball.shape, -left, 0)                
                ball.vx = -ball.vx * BOUNCE
            elif right > width:
                canvas.move(ball.shape, width - right, 0)
                ball.vx = -ball.vx * BOUNCE
            
                #top and bottom walls
            if top < 0:
                canvas.move(ball.shape, 0, -top)
                ball.vy = abs(ball.vy) * BOUNCE
            elif bottom > height:
                canvas.move(ball.shape, 0, height - bottom)
                ball.vy = -abs(ball.vy) * BOUNCE
                if abs(ball.vy) < MIN_BOUNCE_SPEED:
                    ball.vy = 0
                    ball.resting = True
    pass

def onObjectClick(event):
    
    radius = 20 * random.uniform(0.1, 2.0)
    shape = canvas.create_oval(event.x - radius, event.y - radius, event.x + radius, event.y + radius, fill="red")
    balls.append(Ball(shape, radius))

def animate():
    checkForWall()

    # for ball in balls:

    #     if ball.resting:
    #         continue

    #     ball.vy += GRAVITY * TIME_STEP
    #     canvas.move(ball.shape, ball.vx * TIME_STEP, ball.vy * TIME_STEP)
    #     left, top, right, bottom = canvas.coords(ball.shape)
                    
    #     #left and right walls
    #     if left < 0:
    #         canvas.move(ball.shape, -left, 0)                
    #         ball.vx = -ball.vx * BOUNCE
    #     elif right > width:
    #         canvas.move(ball.shape, width - right, 0)
    #         ball.vx = -ball.vx * BOUNCE
        
    #         #top and bottom walls
    #     if top < 0:
    #         canvas.move(ball.shape, 0, -top)
    #         ball.vy = abs(ball.vy) * BOUNCE
    #     elif bottom > height:
    #         canvas.move(ball.shape, 0, height - bottom)
    #         ball.vy = -abs(ball.vy) * BOUNCE
    #         if abs(ball.vy) < MIN_BOUNCE_SPEED:
    #             ball.vy = 0
    #             ball.resting = True

    canvas.after(DELAY_MS, animate)

root = Tk() #instantiate the main window
root.geometry("1024x768") #set the size of the main window
root.title("Physics Engine") #set the title of the main window
root.config(background="black")
canvas = Canvas(root, width=1024, height=768, background="white", highlightthickness=0)
canvas.bind("<Button-1>", onObjectClick)
root.bind("<Escape>", lambda event: root.destroy())
canvas.pack()
animate()

root.mainloop() #place window on screen and listen for events



