import turtle

def draw_circle(x,y,r):
    turtle.up()
    turtle.goto(x,y)
    turtle.down()
    turtle.stamp()
    turtle.up()
    turtle.goto(x,y-r)
    turtle.down()
    turtle.circle(r)


turtle.shape('turtle')
draw_circle(200,200,100)
draw_circle(200,-200,100)
draw_circle(0,0,100)

