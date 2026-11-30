
import matplotlib.pyplot as plt
from numpy import *

space = 0

def square(a,b):
    space = a*b
    return space

while(1):
    try:
        user_input_x1 = float(input("What is the first coordinate of the intervale you want to calculate the space of?"))
        if(user_input_x1<-50 and user_input_x1>50):
            print("Not in x-range")
        else:
            break
    except ValueError:
        print("Not valid input")

while(1):
    try:
        user_input_x2 = float(input("What is the second coordinate of the intervale you want to calculate the space of?"))
        if(user_input_x2<-50 and user_input_x2>50):
            print("Not in x-range")
        else:
            break
    except ValueError:
        print("Not valid input")



x = linspace(-50,50,100)

y=x**2

difference = round(user_input_x2 - user_input_x1,0)


for _ in range(difference):
    space += square()