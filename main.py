from turtle import Screen
from paddle import Paddle
from ball import Ball
import time
import scoreboard
from scoreboard import Scoreboard

# Set up the screen
screen = Screen()
screen.title("Pong Game")
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.tracer(0)

# Create paddles
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball=Ball()
score=Scoreboard()

# Keyboard input
screen.listen()
screen.onkeypress(r_paddle.up_key, "Up")
screen.onkeypress(r_paddle.down_key, "Down")
screen.onkeypress(l_paddle.up_key, "a")
screen.onkeypress(l_paddle.down_key, "z")

game_is_on=True
# Main game loop
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

#detect collision with the wall
    if ball.ycor()>280 or ball.ycor()<-280:
        #it needs to bounce
        ball.bounce_y()
    if (ball.distance(r_paddle)< 50 and ball.xcor()>320) or (ball.distance(l_paddle)< 50 and ball.xcor()< -320):
        ball.bounce_x()
    #detect if the ball out of the paddle
    if ball.xcor()>410:
        ball.reset_position()
        score.l_point()

    if ball.xcor()<-410:
        ball.reset_position()
        score.r_point()

screen.exitonclick()