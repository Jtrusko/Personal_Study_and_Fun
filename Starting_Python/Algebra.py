#remember PEMDAS
#weight calc
print('This will give you your weight in Kilograms and Pounds.')
weight_type=input('Please enter if you are going to use Kilograms(Kgs) or Pounds(lbs): ')
weight_num=int(input('Please enter the numberical value of the weight E.g.( 72, 35, etc.): '))
if weight_type[0].lower() in ('p', 'l'): #looks for the first character in the string
    weight_opposite=str(weight_num*0.45359237) #converts Lbs to Kgs
    print('You weigh: ')
    print(weight_opposite + ' in Kgs')
    print(str(weight_num) + ' in Lbs')
elif weight_type[0].lower() == 'k': #else if statment looking for the first char in the string as a k
    weight_opposite=str(weight_num*2.2046226218) #converts Kgs to Lbs
    print('You weigh: ')
    print(weight_opposite + ' in Lbs')
    print(str(weight_num) + ' in Kgs')
else:
    print('You entered a wrong Weight Type (Kgs or Lbs) please try again.')
    #else statement to exit the code if and L, P or K is not the first char

