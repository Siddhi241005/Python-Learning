#1. Take two numbers from the user and add them.

num1=int(input("Enter 1st number :"))
num2=int(input("enter 2nd number :"))

result = num1 + num2 
print("Addition",result)

#2. Take two numbers and perform addition, subtraction, multiplication and division.

num1=int(input("Enter 1st number :"))
num2=int(input("enter 2nd number :"))

add= num1 + num2
sub=num1 - num2 
multi = num1 * num2 
div = num1 / num2 
print("Addition",add)
print("Substractio",sub)
print("multiplication",multi)
print("division",div)

#3. Take a number and find its square.
num1=int(input("Enter 1st number :"))
result = num1 ** 2
print("Square of the num1 is : ",result)

#4. Take a number and check whether it is even or odd using %.

num1=int(input("Enter a number "))
if num1 % 2 == 0 :
    print("number is even ")
else:
    print ("odd number")
    
#5. Take the user's age and display it.

age=int(input("Enter your age"))
print("your age is :",age)

#6. Take two numbers and check which number is greater.
num1=int(input("Enter 1st number :"))
num2=int(input("enter 2nd number :"))

if num1 > num2 :
    print("num1 is greater than num2")
elif num1 < num2 :
    print("num1 is lower than num2")
else:
    print("both number is equal ")

#7. Take the length and width of a rectangle and calculate its area.

length = int(input("Enter length of rectangle"))
width = int(input("Enter width of rectangle"))

Area = length * width 

print("Area of the rectangle ", Area)