# part A 
# Q:1
name = "Fatima khan"
print( "My name is = ",name)

# Q:2
age= 20
height= 5.4
print("my age is = ",age, " and my height is = ",height)

# Q:3
marks = 34.87
print(type(marks))

# Q:4
is_student = True
print(is_student)

# Q:5
number = input("Enter number of your choice" )
print("the number you entered is ",number)

# Part B
# Q:6 sum of 2 numbers enterd by users

number1 = int(input("Enter first number"))
number2 = int(input("Enter second number"))
print("sum of both numbers is = ", number1 + number2)

# Q:7 checking greater

a= int(input("Enter a number"))
b= int(input("Enter a number"))
if a>b:
    print(a,"is greater")
else:
    print(b," is greater")

# Q:8 even odd
number= int(input("enter a number to check its odd or even"))
if number % 2 == 0:
    print("the number is even")
else:
    print ("the number is odd ")

# Q:9 pass fail
marks= int(input("enter your marks"))
if marks>50:
    print("ohh  you got passing marks")
else:
    print("sorry boss you are faill")

# Q:10
number= int(input("Enter a number"))
if number>10:
    print(number,"is greater than 10")
elif number == 10:
      print (number," is equal to 10")
else:
        print(number,"number is less than 10")

# Mini project
number= int(input("plz bhai sahab last time enter the number..will not ask againnnn"))
if number>0:
     print(number," = wah bhai its a positive integer")
else :
     print("soryyy but the number is as negative as your final markssss")