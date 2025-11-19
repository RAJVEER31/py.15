#Write a Program to check if two numbers are equal without using any comparison operator.
def equal_numbers(a,b):
    if(a^b) != 0:
        print("Numbers are not equal")
    else:
        print("Numbers are equal")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
equal_numbers(num1,num2)