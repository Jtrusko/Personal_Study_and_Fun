def derivative_x(f,x, step_size):
    m=(f(x+step_size) - f(x)) / ((x+step_size) - x)
    return m

def my_function(x):
    return x**2
slope_at_2 =derivative_x(my_function,2, 0.000001)

print(slope_at_2)

from sympy import *
#declare x to sympy
x=symbols('x')

#now just use python syntax to declare a function
f=(x**2)

#Calculate the dervitave of the function
dx_f=diff(f)
print(dx_f) #prints the derivative of f=x^2  ==   f'=2x