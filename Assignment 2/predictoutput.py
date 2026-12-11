x=input("Enter the number:")
print(type(x))

#Output is in String we are not typecasting thats why output is 'str'
# We want typecast it into the int then it works properly

#Correct code
x=int(input("Enter the number:"))
print(type(x)) #Here output is correct it gives us 'int'