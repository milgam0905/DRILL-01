import turtle

def goup():
    turtle.setheading(90)
    turtle.forward(50)
    turtle.stamp()

def goleft():
    turtle.setheading(180)
    turtle.forward(50)
    turtle.stamp()

def godown():
    turtle.setheading(270)
    turtle.forward(50)
    turtle.stamp()

def goright():
    turtle.setheading(0)
    turtle.forward(50)
    turtle.stamp()

def reset():
    turtle.reset()


turtle.shape('turtle')

turtle.onkey(goup, 'w')
turtle.onkey(goleft, 'a')
turtle.onkey(godown, 's')
turtle.onkey(goright, 'd')

turtle.onkey(reset, 'Escape')
turtle.listen()
turtle.mainloop()
turtle.listen()
turtle.mainloop()