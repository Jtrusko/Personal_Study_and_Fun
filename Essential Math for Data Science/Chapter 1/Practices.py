
from sympy import *

x=symbols('x')
f=1/x
positive_infinity = float('inf') #you can also use a oo when you have smypy uploaded
result=limit(f, x, positive_infinity)
print(result)

n=symbols('n')
f=(1+1/n)**n
ePRB=limit(f,n, oo)
print(ePRB) #this will print Eulers number, e
print(ePRB.evalf()) #2.718...
