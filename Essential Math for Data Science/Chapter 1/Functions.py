import sympy
from sympy import *
x=symbols('x') #uses x as a variable or symbol of the axis
f=2*x+1 #linear function
plot(f)

f2=x**2+1 #x^2 function, parabola
plot(f2)

#declaring a function
from sympy.plotting import plot3d #imports 3d plot for use
(a,b)= symbols('a b') #define the symbols a b for the graph
f3=2*a+3*b # f(a,b)=2a+3b
plot3d(f3) #creates a 3d plot