age=25
user_name=('Neil')
print(f'Username:', user_name)
print(f'Age', age)

num1=14
num2=3
whole_num=num1//num2  #the // function will return a rounded number (always rounds down this way)
decimal_num=num1/num2 #the / function will do an actual division and return a float if necessary
print(whole_num)
print(decimal_num)

equation1=3**3 #the ** function is an exponent function so this is 3^2=9

data_tuples=(('name', 'Alice'),('age', 25),('city', 'Wonderland'))
data_dict=dict(data_tuples) #this will create the dictionary and add the tuples
print(data_dict) #this will print out the dictionary tuple pairs

#page32
ascii_value=65
char=chr(ascii_value) #chr converts an integer to a ASCII Value
print(char)

#user inputs together
name=('Neil')
age=30
hrs_wrked=80
ot=17.5
hr_rate=29.42
#calcs
total=(hrs_wrked*hr_rate)+((hr_rate*1.5)*ot)
#string manipiulation
report=f'Employee Name: {name}\nAge: {age}\nTotal Earnings: ${total:.2f}'
#{var} allows to call variable in a string .2f prints a float to 2 decimal places
print(report)

#finalBoss
#3 containers
# 1 with 12L one with 7L and an empty one that can hold 15L
#Transfer the water so that they all hold the same amount of water
c1=12
c2=7
c3=0
water_amt=c1+c2
capacity=c1+c2+c3
final_amt=(water_amt/3)
print(f'The total amount in each bottle should be: {final_amt} Liters in each bottle')
19/34