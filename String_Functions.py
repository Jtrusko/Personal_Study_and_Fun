name=input('Please enter your First and Last name ')
print('Hello ' + name)
string_length=int(len(name)- 1)
print('You have ' + str(string_length) + ' letters in your name.')
space_index=name.find(' ')
fristname=name[0:space_index]
lastname=name[space_index+1:string_length+1]
print('Your frist name is ' + fristname)
print('Your last name is ' + lastname)