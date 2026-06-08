# q1
# a = 10
# b = 3.14
# c = "Hello"
# d = True

# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))

# 3. Write a program to store:

#  your name
#  age
#  percentage
#  whether you passed or failed

# name = input('name:-')
# age = input('age:-')
# percentage = input('percentage:-')
# passed = True 
 
# name = "tanishk"
# age = "22"
# percentage = 12 
# result = "passed"

# print("name:-", name )
# s = "Python"
# print(s[0])
# print(s[-1])
# s = "Programming"
# print(s[3:7])

# if else questions 

#Take a number from the user and check if it is positive or negative.

# a = int(input("tell me a number:-"))
# if a > 0 :
#     print("postive number")
# else:
#     print("negative number")

#    Take a number and check whether it is even or odd.

# a = int(input("tell me a number_= "))
# if a%2 :
#     print("even number")
# else :
#     print("odd number")

#    Take a person’s age and check if they can vote (18+).
# age = int(input("tell me your age :"))
# if age>= 18:
#     print("you can vote")
# else:
#     print(f"you can vote after {18 - age }:")

# age = int(input("tell me your age :"))
# if age>= 18:
#     print("you can vote")
# else:
#     print("you cannot vote")

#    Take a number and check if it is divisible by 5. 
# a = int(input("tell me you number"))
# if a%5==0:
#     print('no is divisible by 5')
# else :
#     print("no is not divisible by 5")

#    Take a temperature and print:

# * “Hot” if above 30
# * “Cold” otherwise

# temp= int(input('what is the temperature'))
# if temp >30:
#     print("temp is hot ")

# else:
#      print("cold")

# 6. Input marks and print grades:

# * 90–100 → A
# * 75–89 → B
# * 50–74 → C
# * Below 50 → Fail

# marks = int(input("tell me your number : "))
# if 90 <= marks <= 100:
#     print('grade - A')
# elif 75 <= marks < 90:
#     print('grade - B')
# elif 50 <= marks < 75:
#     print('grade - C')
# else:
#     print('Fail')

# marks = int(input("tell me your number : "))

# if marks >= 90 and marks <=100:
#     print("A - grade")

# elif marks >= 75 and marks < 90:
#     print(("B-grade"))

# elif marks>=50 and marks < 75:
#     print("C-grade")

# else: 
#     print("fail")



# marks = int(input("tell me your number :"))
# if marks >= 90 and marks <=100:
#     print("Grade-A")
# elif marks >=75 and marks <90:
#     print("grade-B")
# elif marks >=50 and marks <75 :
#     print("grade-C")
# else :
#     print('fail')


#    Take two numbers and print the greater number.

# a = int(input("tell me your number 1 :"))
# b = int(input("tell me your number 2 :"))

# if a>b :
#     print("print a is greater than b")
# else:
#     print("b is greater than a")

#    Take three numbers and print the largest number.


# a = int(input("tell me your number 1 :"))
# b = int(input("tell me your number 2 :"))
# c = int(input("tell me your number 3 :"))

# if a>b:
#     print("a is greater than b")
# elif b>c:
#     print("b is greater than c")
# else: print("c is grater than a ")


#    Input a year and check if it is a leap year.

# year = int(input("tell me your year:"))
# if (year%4 == 0 and year%100 == 0) or (year%400 ==0):
#     print(f"{year} is a leap year ")
# elif year % 100 != 0 and year % 4 == 0:
#     print (f"{year} is a leap year")

# else :
#     print(f"{year} is not a leap year")

#     Input salary:

# * Above 50,000 → High income
# * 20,000–50,000 → Medium income
# * Below 20,000 → Low income

# sal = int(input("tell me your salary"))
# if sal <50000 :
#     print("High Income")
# elif sal <= 20000 and sal > 50000 :
#     print("med income")
# else :
#     print("low income")

#if else ke question

# 16) Accept an integer and Print hello world n times
# 17) Print natural number up to n. 
# 18) Reverse for loop. Print n to 1.
# 19) Take a number as input and print its table
#        5 * 1 = 5
#        5 * 2 = 10 ... up to 10 terms
# 20) Sum up to n terms.
# 21) Factorial of a number
# 22) Print the sum of all even & odd numbers in a range seperately.
# 23) Print all the numbers which are either divisible by 3 or 5 in a range 
# 24) Print all the factors of a number.
# 25) Print the sum of all factors of a number, 50 - 1 + 2 + 5 + 10 + 25 = 43
# 26)  Accept a number and check if it a perfect number or not.
#       A number whose sum of factors(excluding number itself)  = Number 
#       Ex -  6 = 1, 2, 3 = 6
# 27) Seprate each digit of a number and print it on the new line
# 28) Check if the number is Prime or not.
# 29) Accept a number and print its reverse
# 30) Accept a number and check if it is a pallindromic number (If number and its reverse are equal)
#        Ex - 12321 - Rerverse - 12321


# 16) Accept an integer and Print hello world n times

# n = int(input("tell me how many times you wan:"))
# for i in range(n):
#     print("Hello World")

# 17) Print natural number up to n. 

# n = int(input("tell me your no.s till"))
# for i in range(1,n+1):
#     print(i)

# 18) Reverse for loop. Print n to 1.
# n = int(input("tell me your no.s till"))
# for i in range (n,0,-1):
#     print(i)

# 19) Take a number as input and print its table
#        5 * 1 = 5
#        5 * 2 = 10 ... up to 10 terms

# n = int(input("kiss ka table chiye h bhiya tumhe -"))
# for i in range (n,n*11,n):
#     print(i)

# 20) Sum up to n terms.

# a = int(input("tell me your number :- "))

# sum = 0 

# for i in range(1,a+1):
#     sum += i
# print(sum)

 # 21) Factorial of a number

# n = int(input("kaha tak ka factorial chiye h bhai tujhe -"))
# fact = 1
# for i in range(1, n + 1 ):
#     fact = fact * i
# print(fact)

# n = int(input("Enter a number: "))
# fact = 1

# for i in range(1, n + 1):
#     fact = fact * i

# print( fact)

"""
Q1. Write a program that takes a number as input and prints
    whether it is positive, negative, or zero.


num = int(input("tell me your number :- "))

if num >0:
    print("positive number")
elif num<0:
    print("negative number")
else :
    print('zero')"""


"""
Q2. Write a program that takes two numbers as input and prints
    the greater one. If both are equal, print "Both are equal".

"""

"""num = int(input("tell me your 1st no."))
num2= int(input("tell me your 2nd no."))

if num > num2 :
    print("num is greater than num2")
elif num<num2:
    print("num2 is gratere than num")
else:
    print('both are equal')
"""


