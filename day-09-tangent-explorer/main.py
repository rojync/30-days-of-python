import matplotlib.pyplot as plt
import numpy as np

#x+x0
def gradient_cor(w, e):
    w=-50
    while w < e:
        w += 0.01
    return w

#f(x) function
def f(v):
    y_value = v**2
    return y_value

#calculate n
def g(j,k):
    #n = y-mx
    n = f(j)-(acc_gradient(k,j)*j)
    n = round(n,2)
    return n


while(1):

    x = np.linspace(-50,50,100)

    while(1):
        try:
            x0_point = float(input("Which x coordinate you want to know the gradient of?(Choose betweeen -50 and 50)"))
            if((x0_point>=50) and (x0_point<=-50)):
                print("Not acceptable Value")
            else:
                break
        except ValueError:
            print("Not acceptable input!")


    #decreasing difference between x0_point and x
    x_x0 = gradient_cor(x[0],x0_point)

    #acc lim_value
    def acc_gradient(a,b):
        gradient_calc = (f(a)-f(b))/(a-b)
        gradient_calc = round(gradient_calc,2)
        return gradient_calc

    #y = mx + n
    gradient_graph = acc_gradient(x_x0,x0_point)*x + g(x0_point,x_x0)
    quadratic = x**2

    fig, (ax1) = plt.subplots()

    ax1.plot(x,quadratic,label="f(x) = x²")
    ax1.plot(x,gradient_graph, label=f"f'(x) ={acc_gradient(x_x0,x0_point)}*x+{g(x0_point,x_x0)}")

    ax1.legend()
    plt.show()


