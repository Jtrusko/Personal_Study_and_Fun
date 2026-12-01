print('This function is meant to help solve simple derivatives')
derivative=input('Please enter the derivative in the format:'
                 'ax^b+cx+d: ')
try:
    a=derivative[0]
    b=derivative[3]
    c=derivative[5]
    d=derivative[8]
except:
    print('You entered the wrong format')
a=int(a)
b=int(b)
a=int(a*b)
b=int(b-1)
print('(',a,'x ^',b,') +',c)