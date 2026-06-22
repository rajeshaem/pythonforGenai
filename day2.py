#day 2
#Typecasting
#Input funtion
#String concatenation

#Typecasting
#converting one data type to another data type is called typecasting
print("hello world")

a=10
print(int(a))
print(float(a))
print(bool(a))
print(str(a))

b=-2.98
print(int(b))
print(float(b))
print(bool(b))
print(str(b))

c=True
print(int(c))
print(float(c))
print(bool(c))
print(str(c))

#when we try to convert an empty string to int or float it will give us an error because
# it cannot be converted to a number because it does not contain any value.

#the bool of an empty string is False because it does not contain any value, so it is considered as False in boolean context.
#if we have string with some value then the bool of that string will be True because it contains some value, so it is considered as True in boolean context.
d=""
#print(int(d))
#print(float(d))
print(bool(d))
print(str(d))

f="1"
print(int(f))
print(float(f))
print(bool(f))
print(str(f))

#eval function is used to convert a string to a number or a boolean value. It evaluates the string as a Python expression and returns the result.
h="1.2"
print(eval(h))
print(float(h))
print(bool(h))
print(str(h))

#when we try ro convert string to int or float , first it will remove quote from the string and it will check ,value is int 
#if yes , it converts string to int and if value is float then it converts string to float and if value is boolean then it converts string to boolean and if value is not a number or boolean then it will give us an error because it cannot be converted to a number or boolean.


#funtional programming

print(int(float(bool("-124"))))

#input funtion

age=input("enter your age: ")
print("your age is: ",age)