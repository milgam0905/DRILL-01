import turtle
import random

def drun_move():
    turtle.setheading(random.randint(0,360))
    turtle.forward(random.randint(50,300))
    turtle.stamp()

def reset():
    turtle.reset()


turtle.shape('turtle')

turtle.onkey(drun_move, ' ')

turtle.onkey(reset, 'Escape')
turtle.listen()
turtle.mainloop()