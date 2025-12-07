import turtle

# Screen setup
screen = turtle.Screen()
screen.bgcolor("white")
screen.setup(width=600, height=600)

# Register shapes
turtle.shape("square")
turtle.speed(100)
# Maze grid
maze = [
    "XXXXXXXXXXXXXXX",
    "X   X         X",
    "X XXXXX XXXXX X",
    "X X     X     X",
    "X X XXX X XXX X",
    "X X   X X X   X",
    "X XXX X X X XXX",
    "X     X X X   X",
    "XXXXX X X X XXX",
    "X     X   X   X",
    "X XXXXX XXXXX X",
    "X             X",
    "XXXXXXXXXXXXX F"
]

# Turtle setup
player = turtle.Turtle()
player.shape("turtle")
player.color("blue")
player.penup()
player.speed(0)

def move_up():
    newx=player.xcor()
    newy=player.ycor()+24
    player.goto(newx,newy)
def move_down():
    newx=player.xcor()
    newy=player.ycor()-24
    player.goto(newx,newy)
def move_left():
    newx=player.xcor()-24
    newy=player.ycor()
    player.goto(newx,newy)
def move_right():
    newx=player.xcor()+24
    newy=player.ycor()
    player.goto(newx,newy)


screen.listen()
screen.onkey(move_up,'Up')
screen.onkey(move_down,'Down')
screen.onkey(move_left,'Left')
screen.onkey(move_right,'Right')
player.goto(-264,264)
turtle.done()