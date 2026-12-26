from tkinter import *
import random
import math

DELAY_MS = 16
TIME_STEP = DELAY_MS / 1000
GRAVITY = 2000
MIN_BOUNCE_SPEED = 10
POTENTIAL_ENERGY = 0
VELOCITY = 0
MIN_RADIUS = 10
MAX_RADIUS = 40

class Ball:
    def __init__(self, x, y):
        self.shape = None
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.resting = False
        self.ballRandomize()

    def ballRandomize(self):
        self.radius = random.uniform(MIN_RADIUS, MAX_RADIUS)
        self.mass = self.radius ** 2

        if self.radius >= 10 and self.radius < 20:
            self.bounce = random.uniform(0.7, 0.9)
        elif self.radius >= 20 and self.radius < 30:
            self.bounce = random.uniform(0.6, 0.8)
        elif self.radius >= 30:
            self.bounce = random.uniform(0.5, 0.7)

    def move(self):
        self.x += self.vx * TIME_STEP
        self.y += self.vy * TIME_STEP
        pass

balls = []

def checkCollision(ball1, ball2):
    bounce = min(ball1.bounce, ball2.bounce)
    dx = ball2.x - ball1.x
    dy = ball2.y - ball1.y
    distance = math.sqrt(dx ** 2 + dy ** 2)
    if distance <= ball1.radius + ball2.radius:
        # Collision detected
        #distance between the two centers
        nx = dx / distance
        ny = dy / distance

        # Relative velocity
        dvx = ball1.vx - ball2.vx
        dvy = ball1.vy - ball2.vy
        dvn = dvx * nx + dvy * ny

        if dvn <= 0:
            return

        impulse = (1 + bounce) * dvn / (1 / ball1.mass + 1 / ball2.mass)

        ball1.vx -= (impulse * nx / ball1.mass) 
        ball1.vy -= (impulse * ny / ball1.mass)
        ball2.vx += (impulse * nx / ball2.mass)
        ball2.vy += (impulse * ny / ball2.mass)
        
       


def checkForWall():

    width = canvas.winfo_width()
    height = canvas.winfo_height()

    for ball in balls:

        ball.move()
        
        if ball.resting:
            continue
    
        ball.vy += GRAVITY * TIME_STEP
        ball.move()
        canvas.move(ball.shape, ball.vx * TIME_STEP, ball.vy * TIME_STEP)
        left, top, right, bottom = canvas.coords(ball.shape)
                        
        #left and right walls
        if left < 0:
            ball.move()
            canvas.move(ball.shape, -left, 0) 
            ball.vx = -ball.vx * ball.bounce
        elif right > width:
            ball.move()
            canvas.move(ball.shape, width - right, 0)
            ball.vx = -ball.vx * ball.bounce
            
        #top and bottom walls
        if top < 0:
            ball.move()
            canvas.move(ball.shape, 0, -top)
            ball.vy = abs(ball.vy) * ball.bounce
        elif bottom > height:
            ball.move()
            canvas.move(ball.shape, 0, height - bottom)
            ball.vy = -abs(ball.vy) * ball.bounce
            if abs(ball.vy) < MIN_BOUNCE_SPEED:
                ball.vy = 0
                ball.resting = True

def onObjectClick(event):

    
    ball = Ball(event.x, event.y)
    r = ball.radius
    ball.shape = canvas.create_oval(ball.x - r, event.y - r, ball.x + r, ball.y + r, fill="red")
    balls.append(ball)

def animate():

    checkForWall()

    for i in range(len(balls)):
        for j in range(i + 1, len(balls)):
            checkCollision(balls[i], balls[j])
    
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



