# age = 24 
# name = "tanishk"

#1st way 
# print("my name is ", name , "and your age is ", age )

#2nd way 
# print(f" hello kya haal chal {name} and kitne saal ke ho gaye ho {age}")


#you have to conbert the datatype while taking the inputs 
# age = int(input(" enter your age:-")) 

# print (f"my will be age after 6 years is {age+6}")
# name = input ("tell me your name:-")
# print (f"yuor name is {name} and your age after 6 years will be {age + 6 }")

#take input of rate time and principle and calculate the simple intrest 


#(arithemetic operator)
# +,-,/,*,//,** , %

# print (12//5) this will convert every value to interger 

# print(20%2)

# p = int(input( "tell your principle:-"))
# r = float(input("this is the rate of the amount:- "))
# t = float(input("this is the amount of the time:-"))

# p = int(input( "tell your principle:-"))
# r = float(input("this is the rate of the amount:- "))
# t = float(input("this is the amount of the time:-"))
# si = (p*r*t)/100
# ci = p*(1+r/100)**t - p 
# print(f"your simple interest will be { si }")
# print(f"your compund interest will be { ci }")

#comparision operators

#(== , != , < , >, <= , >= )

a = 12 
b =23 

# print(a==b)

# print(12 == 12)

# print(12 != 12 )

# print(12 <90)

# print(80>40)

# print(12 >12)

# print(12 >=12) 

#logical operators 
#(and, or , not )


#and 
#all the opertaions mmust be true if even one of the operation is false i will give false result 
# print(12==12 and 40>30 and 40!= 67 and 40 ==40 and 23 >20 )

#or 
# if all are false i can provide false but if even one operation is true i will provide true 
# print(12 != 12  or 34 <20 or 12==12 )
# print(12 != 12  or 34 <20 or True )

#not
#i will convert to false and false to true 
# print(not 20 ==20 )

#assignment operators 








#if else condition
# age = int(input('tell me your age:-'))
# if age >= 18 : 
#     print("you can vote")
# else :
#     print("you cannnot vote")


# money = int(input("mummy paise do :-"))

# if money == 10:
#     print("mai ja ra chips lene")

# elif money == 50:
#     print("mai ja ra kinder joy lene")

# elif money == 100:
#     print("mai ja ra pizza khane ")

# else:
#     print("kapde lene ja raha hu")

#Accept two numbers and print the greatest between them.

# a= int(input("please tell me your 1st number:"))
# b =int(input("please tell me your 2nd number:"))

# if a>b :
#     print(f"{a} is grater than {b} ")

# elif b > a :
#     print(f"{b}is grater than {a}")

# else:
#     print("both are same")


# gender = input('tell me your gender (m , f):-')

# if gender == 'm' or gender == "M":
#     print("good morning sir" )


# elif gender == "f" or gender == "F":
#     print("good morning mam")

# else :
#     print("gender not defined")

#Accept an integer and check if it is even or odd
 
# n = int(input("tell any no:-"))
# if n%2 == 0:
#     print (f"{n} is even no.")

# else:
#     print(f"{n} is odd no. ")

# name = input("tell me your name:-")
# age  = int(input("tell me your age:-"))

# if age >= 18:
#     print(f"hello {name}you are a valid voter")

# else :
#     print (f"hello {name} you are not a valid voter" )
#     print( f"you will be a valid voter after {18-age} years")

#Accept a year and check if it is a leap year.

# year = int(input("tell me any year :-"))
# if (year%4 == 0 and year%100 != 0) or (year%400 == 0):
#     print(f"{year} is a leap year") 
# elif year % 100 != 0 and year % 4 ==0:

#     print(f"{year} is a leap year ")

# else: 
#     print(f"{year} is not a leap year")

# temp = float(input("tell me the temperature;-"))
# if temp >= -5 and temp <= 10:
#     print("freezzing cold")
# elif temp >=10 and temp <=25:
#     print("pleasent")
# elif temp >= 26 and temp <= 40:
#     print("hot")
# elif temp >= 41 and temp <= 60:
#     print("very hot")
# else:
#     print("not in range")

# a = int(input("tell me your 1st number :-"))
# b = int(input("tell me your 2nd number :-"))
# c = int(input("tell me your 1st number :-"))

# if a == b == c :
#     print ("all are same")
# elif a==b or b==c or c == a :
#     print ("any of two are equall")

# else: 
#     print("non are equall")



# character = input("give me your alphabet:-")
# if character in "AEIOUaeiou":
#     print("vowel")
# else:
#     print("consonent")



# character = input("give me your alphabet:-")

# if character in ('a','e','i','o','u'):
#     print("they are vowel")
# else:
#     print("they are consonant")
# marks = int(input("Tell me your number: "))

# if marks >= 90 and marks <= 100:
#     print("A-grade")

# elif marks >= 75 and marks <= 89:
#     print("B-grade")

# elif marks >= 50 and marks <= 74:
#     print("C-grade")

# else:
#     print("Fail")