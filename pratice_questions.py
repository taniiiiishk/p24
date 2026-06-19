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


"""Q3. Take a number as input. If it is even, print "Even".
    If it is odd, print "Odd".

    Sample Input : 4
    Sample Output: Even

    Sample Input : 9
    Sample Output: Odd"""

"""num = int(input("tell me your number :- " ))

if num % 2 == 0:
    print("no is even")
else :
    print("no is odd")"""

"""
Q4. Write a program that takes a person's age as input.
    If age is 18 or above, print "You can vote".
    Otherwise print "You cannot vote".

    Sample Input : 20
    Sample Output: You can vote

    Sample Input : 15
    Sample Output: You cannot vote
"""

"""age = int(input("tell me your age"))
if age >18 :
    print("you can vote")
else :
    print(f"you can vote after {18-age} years")"""


"""Q5. Print all numbers from 1 to 20 using a loop.

    Sample Output: 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20"""


# for i in range (1,21,1):
#     print(i)

"""
Q6. Print all even numbers from 1 to 50 using a loop.

    Sample Output: 2 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 50"""

# for i in range(2,51,2):
#     print(i)

"""Q7. Take a number n as input and print its multiplication
    table (from 1 to 10).

    Sample Input : 5
    Sample Output:
    5 x 1  = 5
    5 x 2  = 10
    5 x 3  = 15
    5 x 4  = 20
    5 x 5  = 25
    5 x 6  = 30
    5 x 7  = 35
    5 x 8  = 40
    5 x 9  = 45
    5 x 10 = 50
"""
# n= int(input("tell me your number"))
# for i in range (1,11):
#     print(f"{n} x {i} = {n*i}")

"""
Q8. Write a program that takes 5 numbers one by one using a
    loop and prints their sum at the end.

    Sample Input : 10 20 30 40 50
    Sample Output: Sum = 150"""
# sum = 0 
# num = int(input("tell me your number"))
# for i in range (1,num+1):
#     sum += num
#     print("Sum =", sum)

"""Q9. Take a number as input and print whether it is divisible
    by both 3 and 5, only by 3, only by 5, or by neither.

    Sample Input : 15
    Sample Output: Divisible by both 3 and 5

    Sample Input : 9
    Sample Output: Divisible by 3 only

    Sample Input : 10
    Sample Output: Divisible by 5 only

    Sample Input : 7
    Sample Output: Not divisible by 3 or 5"""

# num = int(input("tell me your number "))
# if num %5==0 and num %3==0:
#     print("no is divisible by both 3 and 5 ")
# elif num%5==0 :
#     print("no is divisible by 5")
# elif num%3==0:
#     print("no is divisible by 3")
# else :
#     print("no is divisible by none")

"""
Q11. Write a program that takes a number as input and checks
     if it is a prime number or not.

     Sample Input : 7
     Sample Output: Prime

     Sample Input : 12
     Sample Output: Not Prime"""

# num = int(input("tell me your number"))
# if num<=1:
#     print("nor prime")

# else :
#     print("prime")
"""
Q12. Take a number n as input. Print the sum of all digits
     of that number.

     Sample Input : 1234
     Sample Output: 10

     Sample Input : 9075
     Sample Output: 21
"""

# num = int(input("tell me yuor no. -: "))

# sum =0

# while num > 0 :
#     digit  = num%10 
#     sum += digit
#     num = num//10
# print("sum=" , sum)

"""
Q13. Write a program that takes a number and prints all its
     factors.

     Sample Input : 12
     Sample Output: 1 2 3 4 6 12

     Sample Input : 7
     Sample Output: 1 7"""
# n = int(input("tell me your number:- "))
# for i in range (1,n+1):
#     if n%i ==0:
#         print(i)


# n = int(input("tell me your no> -:"))
# for i in range (1,n+1):
#     if n%i == 0 :
#         print(i)


# n= int(input("tell me your no. -;"))
# for i in range(1,n+1):
#     if n%i == 0:
#         print(i)

"""
Q12. Take a number n as input. Print the sum of all digits
     of that number.

     Sample Input : 1234
     Sample Output: 10

     Sample Input : 9075
     Sample Output: 21
"""

# n = int(input("tell me your no. -:"))

# sum = 0 
# while n > 0 :
#     digit = num%10
#     sum += digit
#     num = num//10
# print("sum=" , sum)


"""
Q12. Take a number n as input. Print the sum of all digits
     of that number.

     Sample Input : 1234
     Sample Output: 10

     Sample Input : 9075
     Sample Output: 21
"""

# n = int(input("tell me your no. -:"))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i)

"""
Q13. Write a program that takes a number and prints all its
     factors.

     Sample Input : 12
     Sample Output: 1 2 3 4 6 12

     Sample Input : 7
     Sample Output: 1 7"""

# n = int(input("tell me your no. -:"))

# for i in range(1,n+1):
#     if n%i==0:
#         print(i)

"""
Q14. Take 10 numbers as input using a loop. Print the largest
     and smallest among them without using max() or min().

     Sample Input : 4 7 1 9 3 6 2 8 5 10
     Sample Output:
     Largest  = 10
     Smallest = 1"""

# n = int(input("tell me your number ;- "))

# largest = n
# smallest =n

# for i in range (n,n+1):
#     n = int(input(f"enter number{i}: "))

#     if num>largest :
#         largest = num

#     if num<smallest:
#         smallest = num
# print("largest=", largest)
# print("smallest", smallest)

# n = int(input("tell me your no."))
# largest = n 
# smallest=n
# for i in range(n,n+1):
#     n = int(input(f"tell me your no.{i} -:"))
#     if num>largest:
#         largest= num
#     if num<smallest:
#         smallest=num
# print("largest=",largest)
# print("smallest",smallest)

"""
Q15. Write a program to check if a number is an Armstrong number.
     (Sum of digits each raised to power of total digit count)

     Sample Input : 153
     Sample Output: Armstrong number

     Sample Input : 123
     Sample Output: Not an Armstrong number"""

#no is armstrong or not 
# num = 153 
# copy = num
# power= len(str(num)) #3
# sum = 0 

# while num> 0:
#     last = num%10 
#     num = num//10
#     sum = sum + last**power

# if copy == sum:
#     print(f"{copy} is a armstrong number")
# else :
#     print("this is not a armstrong number") 


# num = int(input("tell me your no. -:"))
# copy = num 
# power = len(str(num))
# sum = 0 
# while num>0:
#     last =num%10
#     num = num//10 
#     sum = sum+last**power 

# if copy ==sum :
#     print(f"{copy} no is armstrong")
# else:
#     print(f"{copy} no is not armstrong")


"""1. Count Digits

Input: 12345

Logic:

* Number ko repeatedly 10 se divide karo.
* Har iteration me counter +1 karo.
* Jab number 0 ho jaye, counter hi digits hain.

"""
i = int(input('no batao bhai :-'))
count = 0 
while i>0:
    i//=10
    count+=1
print("digit=", count)