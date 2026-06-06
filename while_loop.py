# while loop  -> tabtak chalti h jabtak condition true rehti h 
# while ek keyword hai 
#we have to make while condition false at some point otherwise it will become ifinite loop 



# i = 0 
# while i < 11: # jab tak condition true rahegi loop chalta rahega ifinite
#                 #  time rokne ke liye fakse karna padega staement 
#     if i == 5:
#         break
#     print(i)
#     i +=1



# num = 1054 
# print(1054%10)
# print(105%10)
# print(10%10)
# print(1%10)


# num = 1054 
# while num > 0 :
#     print(num%10)#last digit ko remove kar dega 
#     num = num // 10# last digit ko remove kar dega 
# print("num is ", num)





#sum of numbers using while loop 
# a = int(input("tell me your no."))
# sum = 0 
# while a > 0 :
#     sum += a
#     a -= 1
#     print(sum)

# num = 1054
# sum = 0 
# while num > 0 : 
#     last = num %10 
#     sum += last
#     num = num //10
    
# print("num is ", num)
# print("sum is ", sum)


# check the no. is paillndrome or not 
# num = 1221 
# copy = num 
# reverse = 0 


# while num > 0 : 
#     last = num% 10
#     reverse = reverse * 10 +last 
#     num = num //10 
# if copy == reverse :
#     print(f"{ copy} is a palindrome number")
# else:
#     print (f" {copy} is not a palindrome number")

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

# perfect number ka question 
# num=6 
# sum =0
# for i in range(1,num):
#     if num%i ==0:
#         sum += i 

# if sum == num:
#     print(f"{num}is a perfect number ")
# else :
#     print(f"{num}is not a perfect number")

    


# star pattern printing

# rows = 5 
# for i in range(1,rows+1):
#     print("*" *i)



