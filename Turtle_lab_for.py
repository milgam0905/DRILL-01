import turtle

for x,y,r in [(200,200,50), (-200,-200,30), (100,100,50)]:
    turtle.up()
    turtle.goto(x,y)
    turtle.down()
    turtle.circle(r)
    turtle.write(str((x,y)))