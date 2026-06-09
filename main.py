# a = "talib akram is the best student"

# print(a)

# a = "ghagaghsj"
# print(type(a))

# a = "12"
# a = int(a)
# print(type(a))


a = ""
# print(bool(a))


"""a = "12"
a = float(a)
# print(type(a))"""

# type conversion | unicode and characters

"""a = "A"
print(ord(a))  # Converting character to unicode

b = 472948
print(chr(b))  # converting unicode to character"""

# Explicit type conversion - User converts data type using in built functions
"""a = 12  # 12 is an intiger
a = str(a) #here type of 12 is converted into string
print(type(a))"""  # type a "12" will be printed as string

"""a = "12" #12 is an string
a = int(a) #type converted into intiger
print(type(a))"""  # type will be printed as intiger

"""a = 12
print(bool(a))"""  # there are only 7 falsy values which are always false, i.e."False, 0, 0.0, "", [],(), {}"

"""a = ""
print(bool(a))"""

"""a = 12
print(a/2)"""  # the output=6.0 "Float", python automatically converted the data type. (Implicit type conversion)

# String Indexing (print any specific character from your whole string)

"""a = "Talib"
#print(a[3], a[1], a[-1])  # negative indexing starts from last character"""


# String slicing
"""a = "TALIB AKRAM"
print(a[0:5:1])"""  # 0=Starting point, 11=stop point (Till that number) & 2= steps (can be any steps)

"""a = "COMPUTER SCIENCE"
print(a[9:16:1])"""

"""a = "SHAH ABDUL LATIF"
print(a[5:10:1])"""


"""a = -12.0
b = 6
c = 7
d = 5
# print(a + b + c + d)"""

# using formatted string "Now you can variables in print statement" 'f' is used to accesss this string
"""name = "Talib Akram"
age = "19"
qualification = "12th"
print(f"hello, my name is {name}, i am {age} years old and my qualification is {qualification}")
"""


# Getting input from the user
"""age = int(input("hello, whats your age: "))
print(age)"""

"""pin = str(input("enter your pin: "))

age = str(input("what is your age: "))
print(pin, age)"""

"""number  = int(input("Enter any number: "))
age = int(input("Enter your age: "))
print(number, age)"""


"""number_text = input("Enter a number: ")
print("You entered:", number_text)"""

# Operators | Arithmetic operators

"""num1 = int(input("Enter a whole number: "))
num2 = float(input("Enter a decimal number: "))
result = num1 + num2
print("The sum is:", result)
"""
"""name = str(input("What is your name: "))
age = int(input("What is your age: "))
education = str(input("What is your education: "))
profession = str(input("What is your profession"))
print(f"Your name is: {name}, Your age is: {age}, Your education is: {education} and Your profession is: {profession}")"""

"""a = 8
b = 9
print(a + b) 
print(a - b)
print(a / b)
print(a * b)
"""
"""a = 32
b = 6
print(a // b)"""  # Floor division operator "result only in intigers not in decimals/float"


"""a = 3
b = 2
print(a**b) #exponential operator

print(9**999)

print(40 % 9)"""  # Mod operator "Finds remainder"


# Assignment operator | Simple assignment operator is '=' | Assigns value to variables
"""a = 5
b = "Talib"
c = "talibakram801@gmail.com"""


# Compound Assignment Operator

"""a = 10
a += 10                 #its equivalent to 'a = a+10'
a += 20                 #a=a+20
a += 50                 #a=a+50
print(a)"""


"""a = 10
a -= 5
a /= 2
a *= 6
a **= 7
a //= 7
a %= 7
print(a)"""

# Comparision Operators | Always provide boolean results 'True or False'

"""a = 22
b = 22
print(a != b)
print(a == b)
print(a <= b)
print(a < b)
print(a >= b)
print(a > b)
"""
"""print(ord("A"))
print(chr(65)"""

"""print(ord("A"))
print(ord("B"))
print(ord("C"))
print(ord("D"))"""

"""print("D" > "C" > "B" > "A")"""

"""print("ABC" < "ACB)"""  # Here precedence will be checked

"""print(ord("A") > 34)"""

# Logical Operators 'and, or, not'
"""print(100 == 100 and 200 > 100 and 300 < 400)
print(100 == 100 and 200 > 100 and 300 < 400 and 240 > 500)

print(100 == 120 or 200 != 200 or 350 < 250 or 500 > 600)
print(100 == 120 or 200 != 200 or 350 < 250 or 500 > 600 or 950 != 900)

print(100 == 100)
print(not 100 == 100)

print((200 == 200) != (200 == 201))

print(True and bool(0))"""

"""print(100 == 100 and 200 > 100 and 300 < 400 or 240 > 500 or 400 < 500 and 700 > 800)"""

# Conditional Statements

"""a = 10
if a > 5:
   print("I will do task A")
else:
   print("I will do task B")"""

"""a = 10
if a == 5:
   print("I will do task A")
else:
   print("I will do task B")"""

"""money = int(
   input(
       "Please abbu give me 80,000 PKR, so that i can pay my admision and first year fee: "
   )
)
if money == 80000:
   print("I will pay my admission and first year tuition fee")
elif money == 200000:
   print("I will get admission in IBA university")
else:
   print("I will get admission next year")"""


"""num1 = int(input("please provide me first number: "))
num2 = int(input("please provide me second number: "))
if num1 > num2:
   print(f"{num1} is greater than {num2}")
elif num2 > num1:
   print(f"{num2} is greater than {num1}")
else:
   print(f"both the numbers {num1} and {num2} are equal")"""


"""gender = input("Please tell me your gender as character (M or F): ")
if gender == "M" or gender == "m":
    print("Hello sir, Welcome to our school")
elif gender == "F" or gender == "f":
    print("hello ma'am, Welcome to our school")
else:
    print("Unidentified Gender")"""

"""num = int(input("please tell me your number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")"""

"""name = input("Tell me your name: ")
age = int(input("Tell me your age: "))
if age >= 18:
    print(f"Hello {name}, You are a valid voter")
else:
    print("Invalid voter (minimun 18 years age is required)")
    print(f"Now you can vote after {18 - age} years.")"""

"""year = int(input("tell your year: "))
if year % 100 == 0 and year % 400 == 0:
    print("its a leap year")
elif year % 100 != 0 and year % 4 == 0:
    print("its a leap year")
else:
    print("its a normal year")"""


"""temperature = int(input("tell me your area's temperature: "))
if temperature < 0:
    print("Freezing Cold")
elif temperature >= 0 and temperature < 10:
    print("Very Cold")
elif temperature >= 10 and temperature < 20:
    print("Cold")
elif temperature >= 20 and temperature < 30:
    print("Pleasant")
elif temperature >= 30 and temperature < 40:
    print("Hot")
else:
    print("Very Hot")"""

"""marks = int(input("Enter your marks between 0 to 100: "))
if marks >= 90 and marks == 100:
    print("Grade: A")
elif marks > 100:
    print("Exeeded")
elif marks < 0:
    print("Undefined Marks")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
else:
    print("Fail")"""

"""role = input("Enter your type of user, [Admin], [Moderator] or [User]: ")
if role == "Admin" or role == "admin":
    print("Full System Access Granted.")
elif role == "Moderator" or role == "moderator":
    print("Limited Access Granted.")
elif role == "User" or role == "user":
    print("Basic Access Granted.")
else:
    print("Access Denied!")"""

"""num = int(input("Enter any intiger: "))
if num > 0 and num % 2 == 0:
    print("Positive Even Number")
elif num > 0 and num % 2 != 0:
    print("Positive Odd Number")
elif num < 0:
    print("Negative Number")
else:
    print("Number is Zero")"""

"""amount = float(input("Enter your total amount of shopping: "))
if amount >= 5000:
    print(
        f"Total Bill Amount = {amount}\nDiscount Availed = 20%\nFinal Bill = {amount - (amount*20/100)}"
    )
elif amount >= 3000:
    print(
        f"Total Bill Amount = {amount}\nDiscount Availed = 10%\nFinal Bill = {amount -(amount*10/100)}"
    )
else:
    print(
        f"Total Bill Amount = {amount}\nDiscount Availed = 0%\nFinal Bill = {amount}\nDiscount can be availed on minimum of PKR 3000 shopping"
    )"""

"""print("Enter Three Sides of a Triangle")
side1 = int(input("Enter First Side: "))
side2 = int(input("Enter Second Side: "))
side3 = int(input("Enter Third Side: "))
if side1 + side2 > side3 and side2 + side3 >side1 and side1 + side3 > side2:
    print("Valid Triangle")
    if side1 == side2 == side3:
        print("Equilateral")
    elif side1 == side2 or side1 == side3 or side2 == side3:
        print("Isosceles")
    else:
        print("Scalene")
else:
    print("Not a Valid Triangle!")"""


"""units = int(input("Enter consumed electricity units: "))
bill = 0
if units <= 100:
    bill = units * 10
    print(f"Your bill is {bill}")
elif units <= 200:
    bill = 1000 + ((units - 100) * 15)
    print(f"Your bill is {bill}")
else:
    bill = 2500 + ((units - 200) * 20)
    print(f"Your bill is {bill}")
    if bill > 3000:
        surcharge = bill * (10 / 100)
        bill = bill + surcharge
        print(
            f"10% Surcharge Applied = {surcharge}\nYour total electricity bill is {bill}"
        )"""


# For loop

"""a = "hello world, "
print(a * 100)"""

"""print(100 * "hello world, ")"""

"""a = range(1, 31, 1)
for i in a:
    print(i)"""

"""for i in range(1, 31, 1):
    print(i)"""

"""for i in range(30, 16, -1):
    print(i)"""

"""n = int(input("which table do yo want? "))
for i in range(n, n * 10 + 1, n):
    print(i)"""

# Using index values to print/access specific or all characters of a string
"""a = "talib"
for i in range(5):
    print(a[i])"""

"""a = "TALIB AKRAM IS A GOOD STUDENT"
print(len(a)) #Finding length of a
for i in range(len(a)):
    print(a[i])"""

# Iterating directly over the string without using index values
"""a = "TALIB AKRAM IS A VERY GOOD STUDENT"
for i in a:
    print(i)"""

# using if-else, break and continue statements in loop "for else loop"

"""for i in range(1, 21):
    if i == 10:
        continue
    print(i)"""

"""or i in range(1, 21):
    if i == 10:
        break
    print(i)"""

"""for i in range(1, 21):
    if i == 15:
        print("break statement is executed")
        break
    print(i)
else:
    print("break statement is not executed")"""


"""for i in range(1, 21):
    if i == 57:
        print("break statement is executed")
        break
    print(i)
else:
    print("break statement is not executed")"""


"""n = int(input("tell me any number: "))
for i in range(n):
    print("hello world")"""

"""n = int(input("tell me natural number: "))
for i in range(1, n + 1, 1):
    print(i)"""


"""n = int(input("please tell me number: "))
for i in range(n, 0, -1):
    print(i)"""


"""n = int(input("please tell me any number: "))
for i in range(1, 11):
    print(f"{n} * {i} = {n*i}")"""


"""n = int(input("please tell me any number: "))
for i in range(1, n + 1, 1):
    print(i)"""


"""n = int(input("please tell me any number: "))
sum = 0
for i in range(1, n + 1):
    sum = sum + i
print(f"your sum is: {sum}")"""


"""n = int(input("please tell your number: "))
factorial = 1
for i in range(1, n + 1):
    factorial = factorial * i
print(f"your factorial is: {factorial}")"""


"""n = int(input("please tell your number: "))
even = 0
odd = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        even = even + i
    else:
        odd = odd + i
print(f"your sum of even numbers is: {even} and sum of odd numbers is: {odd}")"""


"""n = int(input("please tell me your number: "))
for i in range(1, n + 1):
    if n % i == 0:
        print(i)"""


"""n = int(input("please tell me your number: "))
sum = 0
for i in range(1, n):
    if n % i == 0:
        sum = sum + i

if sum == n:
    print(f"{n} is a perfect number")
else:
    print(f"{n} is not a perfect number")"""

"""name = input("Enter your name here:- ")
reverse = ""
for i in range(len(name) - 1, -1, -1):
    reverse = reverse + name[i]

if name == reverse:
    print("Pellindrom")
else:
    print("not pellindrom")"""


"""n = int(input("please tell me your number: "))
count = 0
for i in range(1, n + 1):
    if n % i == 0:
        count = count + 1
if count == 2:
    print(f"{n} is a prime number")
else:
    print(f"{n} is not a prime number")"""


"""a = "TALIB AKRAM BHELLAR"
b = ""
for i in range(len(a) - 1, -1, -1):
    b = b + a[i]
print(b)"""

"""a = input("tell me your character: ")
b = ""
for i in range(len(a) - 1, -1, -1):
    b = b + a[i]
if a == b:
    print(f"{a} is a pellindrom character")
else:
    print(f"{a} is not a pellindrom character")"""

"""a = "hgjhf&*^%^%*()HUJ74836357"
digits = 0
symbols = 0
char = 0
for i in a:
    if i.isdigit():
        digits += 1
    elif i.isalpha():
        char += 1
    else:
        symbols += 1
print(
    f"your digits are {digits}, your characters are {char} and your symbols are {symbols}"
)"""


"""print(dir(str))
"""

# While loop

"""a = 1
while a <= 30:

    print(a)
    a += 1"""

"""a = int(input("Tell your number to separate all digits: "))

while a > 0:

    print(a % 10)
    a = a // 10"""


"""num = int(input("Enter number to reverse it: "))
rev = 0
while num > 0:
    rev = rev * 10 + num % 10
    num = num // 10
print(rev)"""


"""n = int(input("Enter number for pallindromic checking: "))
rev = 0
copy = n
while n > 0:

    rev = rev * 10 + n % 10
    n = n // 10
if rev == copy:
    print(f"{copy} is pallindromic number")
else:
    print(f"{copy} is not a pallindromic number")"""


# Number guessing game using while loop
"""print("Enter some details to begin:")
name = input("Full Name: ")
age = int(input("Age: "))
education = input("Your Education: ")

print("Lets start the game")

import random

num = random.randint(1, 50)
tries = 0

while True:
    guess = int(input("Guess any number between 1 - 50: "))
    if num == guess:
        tries += 1
        print(f"You guessed a correct number in {tries} tries")
        break
    elif num > guess:
        tries += 1
        print("Try a little bigger number")
    elif num < guess:
        tries += 1
        print("Try a little smaller number")
    else:
        print("You guessed wrong number, Please Try Again!")
    if tries == 5:
        print("You have reached maximum attempts, please try your luck next time")
        print(
            f"By the way, the correct number was {num}"
        )
        break"""


# Functions in python
"""def talib():   #Function definition
    print("Talib akram is a good student")

talib()"""  # function calling

# positional argument
"""def sum(a, b):  #Accepting parameters (a & b)  [Function definition]
    print(f"The sum of your numbers is: {a + b}")


sum(12, 13)"""  # Passing arguments (12 & 13) [Function calling] (Positional arguments)


"""def mult(a, b, c, d):
    print(f"Multiplication is {a*b*c*d}")


mult(2, 3, 4, 5)"""


"""def dev(a, b, c, d):
    print(f"division is {a/b/c/d}")


dev(160, 80, 40, 20)"""


"""def sum(a, b):
    print(f"Sum is: {a + b}")


sum(10, 10)
sum(20, 20)
sum(30, 30)"""

# Keyword arguments
"""def details(name, age):
    print(f"My name is {name} & my age is {age}")


details(age=19, name="Talib akram")"""

# Default argument
"""def sum(a, b=10):  # Already provided value to b parameter [Default value]
    print(f"sum is {a+b}")


sum(20) """  # value already provided to b


"""def sum(a, b=10):  # value already provided to b
    print(f"sum is {a + b}")


sum(20, 30)"""  # value of b replaced with 30 [so, b = 30]

# Checking if string is pallindrome or not
"""def pallindrome(st):
    rev = ""
    for i in range(len(st) - 1, -1, -1):
        rev = rev + st[i]
    if rev == st:
        print(f"{st} is pallindrome")
    else:
        print(f"{st} is not a pallindrome")


pallindrome("talib")
pallindrome("namam")
pallindrome("Naman")
pallindrome("NamaN")
pallindrome("nAMaN")"""

# Getting input from user and the checking pallindromic property
"""def pallindrome(st):
    rev = ""
    for i in range(len(st) - 1, -1, -1):
        rev = rev + st[i]
    if rev == st:
        print(f"{st} is pallindrome")
    else:
        print(f"{st} is not a pallindrome")


pallindrome(input("Enter any string: "))
"""

# use case of Return "it provide the value to function from where it is called"

"""def hello():
    return "Hello how are you" #returns the value "Hello how ere you" to function "hello" when it is calling

print(hello())"""  # calling "hello" function & printing the value of returned value "Hello how are you"


# Data Structures "DS":- Representing data in structured way is called DS

# 1. LIST
# SYNTAX:
"""numbers = [12,20,30,45,60]                                #for intigers
names = ["Ahmed", "Talib", "Masoom", "Students"]       #For strings
mix = [12,13,14,15.6,1.4,True,"Talib", print()]       #Mixed values of all data types
"""

# Lists basics
# List indexing & Slicing

"""numbers = [
    12,
    13,
    11,
    10,
    8,
    30,
    True,
    "Talib",
    print(),
]  # indexing "Start from 0 - as 0 = 12, 1 = 13 etc"
print(
    numbers[0]
)  # list slicing "Accessing any specific character in list"""


"""numbers = [
    12,
    13,
    11,
    10,
    8,
    30,
    True,
    "Talib",
    print(),
]  # indexing "Start from 0 - as 0 = 12, 1 = 13 etc"
print(
    numbers[0 : len(numbers) : 2]
)  # list slicing "Accessing any specific character in list"""

"""numbers = [
    12,
    13,
    11,
    10,
    8,
    30,
    True,
    "Talib",
    print(),
]  # indexing "Start from 0 - as 0 = 12, 1 = 13 etc"
print(numbers[8:0:-1])  # list slicing "Accessing any specific character in list"""

# Modifying value of list using list indexing "index values"
"""numbers = [10, 20, 31, 40, 50]
numbers[2] = 30             #31 replaced by 30
print(numbers)              #printing modified version
print(numbers[2])           #printing modified number in list"""


# List Traversing & Methods "Accessing list using loop"

# 1st way "Using indexing" (Recommended way)
"""numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
for i in range(len(numbers)):
    print(numbers[i])"""


# 2nd way - Using loop directly on values "Accessing values of list directly without using index values"
"""numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
for i in numbers:
    print(i)
"""

# Methods - a kind of function which is defined in a class
# print(dir(list))
# help(list)

# 1. 'append' method to add more new values to your list at the end only

""" a= [1, 2, 3, 4, 5, 6]
a.append(7)
a.append(8)
a.append("Talib")
print(a)"""


# 2. 'insert' method - used to ensert new values in your list on any position using index

"""a = [1, 2, 3, 5, 6]
a.insert(3, 4)
a.insert(6, 7)
a.insert(7, 8)
a.insert(0, 0)
print(a)"""


# 3. 'extend'- adds multiple elements at the end of list
"""a = [1, 2, 3, 4, 5, 6]
a.extend([7, 8, 9, 10])
print(a)"""


# 4. 'remove' - remove the first occurance of any number
"""a = [1, 2, 3, 4, 5, 6]
a.remove(2)
print(a)"""


# 5. 'pop' - removes the element at given index and stores the removed element in new variable
"""a = [1, 2, 3, 4, 5, 6]
removed = a.pop(3)
print(a)
print(removed)"""


# 6. 'index' - finds the index of any number and store it in a new variable
"""a = [1, 2, 3, 4, 5, 6]
find_index = a.index(6)
print(find_index)"""


# 7. 'count' - counts occurences of any number in the list
"""a = [1, 2, 5, 5, 5, 3, 4, 5, 6]
count_5 = a.count(5)
print(count_5)"""


# 8. 'sort' - sort the list in ascending order
"""a = [1, 3, 9, 3, 5, 55, 33, 53, 9, 2, 6, 0, 23, 15]
a.sort()
print(a)
"""

# 9. 'reverse' - reverse the list order
"""a = [1, 2, 3, 4, 5, 6]
a.reverse()
print(a)"""

# 10. 'copy' - creates a copy of list and stores in a variable
"""a = [1, 2, 3, 4, 5, 6]
copy = a.copy()
print(copy)"""

# 11. 'clear' - removes all elements from the list
"""a = [1, 2, 3, 4, 5, 6]
a.clear()
print(a)
"""
# some questions
# 1. printing positive and negative numbers of a list

"""a = [1, 2, 3, 4, 5, 6, 7, -2, -3, -4, -5, -6, -7]
print("Positive elements are:")
for i in a:
    if i > 0:
        print(i)
print("Negative elements are:")
for i in a:
    if i < 0:
        print(i)"""

# 2. mean of list elements (Average of list elements)
"""a = [1, 2, 3, 4, 5, 433, 433, 433, 656, 76, 78, 8, 87, 8, 56, 3, 2, 1, 3, 6]
sum = 0

for i in a:

    sum = sum + i

print(f"Your mean is {sum / len(a)}")"""

# 3. finding greatest element in list

"""a = [
    1,
    2,
    3,
    4,
    5,
    6,
    54,
    12,
    11,
    9,
    432,
    1,
    33,
    90,
]
greatest = a[0]
index = 0
for i in range(len(a)):
    if a[i] > greatest:
        greatest = a[i]
        index = i
print(f"the Greatest number in list is {greatest}")
print(f"Its index value is {index}")"""


# 4. Finding second largest number

"""a = [
    1,
    989,
    2222,
    3432,
    2,
    3,
    4,
    5,
    6,
    54,
    12,
    11,
    9,
    432,
    1,
    33,
    90,
]
greatest = a[0]
sec_greatest = a[0]
index1 = 0
index2 = 0
for i in range(len(a)):
    if a[i] > greatest:
        greatest = a[i]
        index1 = i
print(f"greatest number is: {greatest} & its index value is: {index1}")
for i in range(len(a)):
    if a[i] < greatest and a[i] > sec_greatest:
        sec_greatest = a[i]
        index2 = i
print(f"second greatest number is: {sec_greatest} & its index is: {index2}")"""


# OR
"""a = [1, 989, 2222, 3432, 2, 3, 4, 5, 6, 54, 12, 11, 9, 432, 1, 33, 90, 1500, 2500]
greatest = a[0]
sec_greatest = a[0]
index1 = 0
index2 = 0
for i in a:
    if i > greatest:
        sec_greatest = greatest
        greatest = i
        index1 += 1
    elif i > sec_greatest:
        sec_greatest = i
    index2 += 1
print(f"greatest number is: {greatest} & its index value is: {index1}")

print(f"second greatest number is: {sec_greatest} & its index is: {index2}")"""


# 5. check if list is sorted or not

"""a = [1, 2, 3, 4, 5, 6, 7, 8, 10, 15, 11, 14]
for i in range(len(a) - 1):
    if a[i] < a[i + 1]:
        continue
    else:
        print("List is not sorted")
        break
else:
    print("List is sorted")"""


# TUPLE  | Tuple are immutable (you can not change values like list)
# SYNTAX:
"""numbers = (12,20,30,45,60)                                #for intigers
names = ("Ahmed", "Talib", "Masoom", "Students")       #For strings
mix = (12,13,14,15.6,1.4,True,"Talib", print())       #Mixed values of all data types"""


# Tuple Traversing |

# 1st way "Using indexing" - accessing values of tuple
"""numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 0)
for i in range(len(numbers)):
    print(numbers[i])"""


# 2nd way - Using loop directly on values "Accessing values of tuple directly without using index values"
"""numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 0)
for i in numbers:
    print(i)
"""

# Methods of tuple
# 1. 'index' - finds the index of first occurence of any element in the tuple

"""a = (
    1,
    3,
    5,
    6,
    2,
    3,
    48,
    9,
    6,3,4,5,6,5,43,3,3,3,4,4,6,6,5,5,5,4,44,4
)
index = a.index(6)
print(index)"""


# 2. 'count' - counts the occurrence of any element in the tuple

"""a = (4, 5.5, 3.3, 2, 9, "Talib", "T", "T", "M", "T")
count_T = a.count("T")
print(count_T)"""

# Tuple unpacking
"""a, b, c, d, e = (1, 2, 3, 4, 5)
print(e)
print(b)"""


# SETS - sets are mutable : you can change the values of set
# you can not use duplicate values in sets
# stes are semi-hetrogenius it can store some data types in sets like : strings, numbers, tuples. but not everything
# hash() - each value in set is hashed using hash() function in python,
# hash values are not same all the time thats why sets are unordered

"""a = "Hello"
print(hash(a))"""


# SYNTAX
"""a = {1,2,3,4,5}
b = {1,2,"talib", (3,4)}"""

# sets traversing
# only one way - Accessing values of set directly without using index values
"""a = {1, 2, 40, 30, "talib", 50, 45, 9, 7, 3, 4, 5}
for i in a:
    print(i)"""  # it prints values in unordered way because it works on hash values and hash values are changeable every time


# Methods in set -
# 1. 'add' - adds an element to the set
"""a = {1, 2, 40, 30, "talib", 50, 45, 9, 7, 3, 4, 5}
a.add(99)
a.add("akram")
print(a)"""


# 2. 'remove' - removes given element (shows error if not found)
"""a = {1, 2, 40, 30, "talib", 50, 45, 9, 7, 3, 4, 5}
a.remove("talib")
print(a)"""

# 3. 'discard'- removes given element (no error if not found)
"""a = {1, 2, 40, 30, "talib", 50, 45, 9, 7, 3, 4, 5}
a.discard(200)
print(a)"""


# 4. 'pop' - removes a random element
"""a = {1, 2, 40, 30, "talib", 50, 45, 9, 7, 3, 4, 5}
popped = a.pop()
print(a)"""

# 5. 'clear' - removes all elements
"""a = {1, 2, 40, 30, "talib", 50, 45, 9, 7, 3, 4, 5}
a.clear()
print(a)"""

# 6. 'Union' - prints all elements of given sets
"""a = {1, 2, 3}
b = {3, 4, 5}
c = a.union(b)
print(c)  #or you can directly use ''print(a|b)'' insted of union() function"""

# 7. 'Intersection' - prints only common elements of given sets
"""a = {1, 2, 3}
b = {3, 4, 5}
c = a.intersection(b)
print(c)  # or ypu cam use 'print(a & b)' instead of using intersection() function"""

# 8. 'Difference' - removes the common elements from the first set and print the result of 1st set
""""a = {1, 2, 3}
b = {3, 4, 5}
c = a.difference(b)  # or ypu can use "print(a - b)" simply
print(c"""


# 9. 'symmetric_difference' - removes common elements from given sets and prints combined result

"""a = {1, 2, 3}
b = {3, 4, 5}
c = a.symmetric_difference(b)       # or you can use simple shorcut 'print(a^b)' 
print(c)"""


# Dictionaries
"""a = {}
print(type(a)) """  # emppty set is always a dictionary

# SYNTAX
"""a = {1: "Hello", 2: 12}
print(a)"""

"""a = {1: "Hello", 2: 12}
a[2] = "Talib"     # Changing value in dictionary using its key value
print(a)"""


"""a = {
    1: "Hello",
    2: 12,
    "cat": "Cute",
}  # here "cat" is a key and its value is "Cute"

print(a)
print(a["cat"])"""

"""a = {
    1: "Hello",
    2: 12,
    "cat": "Cute",
}
a.update({2: "Talib"})  #updating value
a.update({3: "Student"})   #creating new value

print(a)"""


"""a = {
    1: "Hello",
    2: 12,
    "cat": "Cute",
}

a[2] = "Talib"  # updating current value
del a["cat"]    #deleting value
a[3] = "student"  # creating new value
print(a)"""

# Dictionary traversing
"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
for i in a:
    print(i)"""  # it will print all the keys not values of keys


"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
for i in a:
    print(a[i]) """  # Now it will print all the values of keys


"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
for i in a.values():  #directly accessing only values of all keys without using "a[i]"
    print(i)"""


"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
for i in a.keys(): #directly accessing all keys without values
    print(i)"""


# Dictionary Methods
# help(dict)
# 1. 'clear' - removes all items from dictionary
"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
a.clear()
print(a)"""

# 2. 'copy' - returns a shallow copy
"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
a2 = a.copy()
a2[6] = 70 # changes value without effecting original 'a' because 'a2' is a shallow copy of 'a'
print(a2) # print updated version of a2
print(a)  # print original version of a"""


# 3. 'get' - assigns the given key's values to new variable
"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
a2 = a.get(5)  # 5 is key, value of 5 will be copied to a2
print(a2)  # print the copied value of a2"""

# 4. 'items'- prints items of dictionary
"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
print(a.items())"""


# 5. 'keys' - returns only keys of dictionary
"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
print(a.keys())"""


# 6. 'pop' - removes any specified key and return the correspondung value
"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
a.pop(4)
print(a)"""

# 7. 'popitem'- removes item (key,value)
# there are more methods in dictionaries

# questions
# 1. write a python script to merge two dictionaries

"""a1 = {1: 10, 2: 20, 3: 30, 4: 40}
a2 = {10: 100, 20: 200, 30: 300, 40: 400}
for i in a2:
    a1[i] = a2[i]
print(a1)"""


# 2. write a program to sum all values of a dictionary
"""a = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
sum = 0
for i in a:
    sum = sum + a[i]
print(f"Sum of all values of dictionary is: {sum}")"""

# 3. Write a program to count frequency of each element in a list
"""a = [1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 45, 5, 5]
d = {}
for i in a:
    if i in d.keys():
        d[i] += 1
    else:
        d[i] = 1
print(d)"""

# 3. write a python program to combine two dictionaries by adding values to common keys
"""a1 = {1: 10, 2: 20, 3: 30, 4: 40}
a2 = {1: 100, 20: 200, 3: 300, 40: 400}

for i in a2:
    if i in a1.keys():
        a1[i] = a1[i] + a2[i]

    else:
        a1[i] = a2[i]

print(a1)"""


# Exeption Handling
# exeptions: these are errors exept three errors (1. syntax error, 2. indentation error, 3. tab space errror)
# exeptions are all the errors exept these three errors
# Exeption Handling is handling these all errors so the program execution cannot disrupt


# Zerp divion error:
"""n = int(input("Enter any number: "))
try:
    print(10 / n)
except ZeroDivisionError:
    print("Sorry, you cannot divide any number by zero.")
print("Division Done")"""


# if any other than zero divion error occur
""""n = int(input("Enter any number: "))
try:
    print(10 / n)
except Exception as err:
    print(f"Sorry, there is an error as {err}")
print("Division Done")"""


# using 'else': if exception block runs else will not run, if exception block doesnot run else will be run
""""n = int(input("Enter any number: "))
try:
    print(10 / n)
except Exception as err:
    print(f"Sorry, there is an error as {err}")
else:
    print("Good, there is no exception error")"""


""""n = int(input("Enter any number: "))
try:
    print(10 / n)
except Exception as err:
    print(f"Sorry, there is an error as {err}")
    print("Division not done")
else:
    print("Good, there is no exception error")
    print("Division Done")"""


# use of 'finally': Runs code no matter what, whether there is an exception or not

""""n = int(input("Enter any number: "))

try:
    print(10 / n)

except Exception as err:
    print(f"Sorry, there is an error as {err}")
    print("Division not done")

else:
    print("Good, there is no exception error")
    print("Division Done")

finally:
    print("Program finished")"""


# use of 'raise': manually throws an error
""""age = int(input("Tell your age: "))
try:
    if age > 18 or age < 10:
        raise ValueError("your age must be between 10 & 18")
    else:
        print("Welcome to the university")

except Exception as err:
    print(f"an error occured as {err}")

print("Shah Abdul Latif University Khairpur")"""


# FILE HANDLING: it means Creating, reading, updating, deleting (CRUD) operstions that we perform in files

# 'r' : reading a file which exists in your system
# """p = open(r"C:\Python Talib\pyhton.txt")
# print(p.read())"""

# 'w' : creates or overwrites a file if exists
""""p = open("spidermain.txt", "w")
p.write("This is txt file which is created for the purpose of writting of this file.")
p.close"""

# 'a' : Appending/adding some thing new to the created file
""""p = open("spidermain.txt", "a")
p.write(
    "so, iam going to write this file and i will start this from the bigenning of spiderman"
)
p.close"""


# 'x' : only creates a new file
""""p = open("ironman.txt", "x")"""
