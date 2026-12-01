#lets make a summation for (i, in the function 2*i in the range 1 to 5
summation=sum(2*i for i in range(0,6))
print(summation)

#remember about the index at pos 0 is the starting point
#summation of elements in python
x=[1,4,6,2]
n=len(x)
summation2=(sum(10*x[i]) for i in range(0,n))
print(summation2)

from sympy import *
i,n = symbols('i n')
#iterate each element i from 1 to n
#then multiply and sum
summation3=Sum(2*i,(i,1,n))
#specify n as 5
#iterating the numbers 1 through 5
up_to_5=summation3.subs(n,5)
print(up_to_5.doit()) #30

#simplify expressions with sympy
#from sympy import *
q=symbols('q') #makes a symbol q to be used in an equation like a str
expr=q**2/q**5
print(expr)

