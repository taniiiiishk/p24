# # funv ka name = variable ka naam.
# def greet():   # fuction creation 
#     #empty space ko indent block bolte hai 
#     print("hello world")
# greet() # fuction calling 




# def greet():  #parameters 

#     name = input("tell me your name")
#     print(f"hello {name}!")
# greet() #arguments 



# def greet(name):
#     print(f"Hello {name}!")
# greet("Tanishk")

#que print greatest b/w 2 variable. 
# def greatest():
#     first = 10
#     second = 25
#     if first>second :
#         print(f"{first} is greater than {second}")
#     elif second> first :
#         print(f"{second} is greater than {first}")
#     else:
#         ("both are equal")
# greatest()

# def number():
#     num = 153 
#     copy = num
#     power= len(str(num)) #3
#     sum = 0 

#     while num> 0:
#         last = num%10 
#         num = num//10
#         sum = sum + last**power

#     if copy == sum:
#         print(f"{copy} is a armstrong number")
#     else :
#         print("this is not a armstrong number")   
# number()

# def palindrome(name):
   
#     reverse = name[::-1]
#     if name == reverse:
#         print(f"{name} is a palindrome")
#     else :
#         print(f"{name} is not a palindrome")
# palindrome("madam")


"""

return statement


"""


# def add():
#     a= 10 
#     b= 24
#     print(a+b)
# add()






# def greet():
#     return ("hello")
# print(greet())

# def add():
    
#     a= 10 
#     b= 24
#     c = a+b 
#     return c
# print(add())

# parameter 

# def add(). ye bracket ke ander jo bhi code rahega vo hota h parameter 
"""
arguments 

jab function call karna hota h 
"""

"""
def add(a,b):  # fuction define karte waqt parameters bante h 
    print(a+b)
add(10,20) #fuction call karte waqt arrguments bante h """


"""
def add(a:int,b:int):
    print(a+b)
add(10,10)"""
"""
def add(a,b=0): #default parameter
    print(a+b)
add(10)"""




#question 

"""accept an parameter named as "n" and print factorial of using function """

def fact(n:int):

    factz = int(input("bhai kiska factorial chiye h -"))
    fact = 1
    for i in range(1,n+1):
        fact = fact * i #shorthand operator
    return(fact)
print(fact(5))

