from turtle import *
shape("turtle")
speed(7)
color("red")
pensize(7)
lados = 10
angulo = 360 / lados

for i in range(100):
    forward(100)
    left(angulo)
    
done()
