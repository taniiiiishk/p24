"""
Data Structure(Advanced Data Types)
1. list 
2. dictionary
3. tuples 
4. set 
"""

#1. list 
"""
denoted by -> []square brakets 
1. heterogenous data structure - multiple types ko print kara sakte h 
2. iss ke ander ma iduplicated values bhi rakh sakta hu 
3. list id ordered
4. mutable -> we can change the value the of the item in the list 

"""
#1. = [ empty list ]
# l = [10,20,30,40,50]
# print(l)
# print(type(l))

# l = [10,20.0,"True"]
# print(l)
 
# l = [10,30,30,50,50]
# print(l[3])

# l = [10,20,30,40,50]
# l[3]=400  #item assignment
# print(l)


# l = [10,20,30,40,50]
# l[3]=400 #item assignment
# # l[5] = 100 -> index out of range 
# print(l)

# l = [10,20,30,40,50]

#item wise loop
# for i in l:
#     print(i)


#index wise loop
# l = (10,20,30,40,50)
# for i in range(len(l)): #i -> 0,1,2,3,4
#     print(i,l[i])
#  #i -> index of list 
#  #l -> item at list 


# l = (1,67,10,25,14,77)

# for i in range(len(l)):
#     if l[i]>15:
#         print(i,l[i])
 

# #sum all the element of the list 
# l = [10,20,30,40,50]
# sum = 0
# for i in l:
#     sum += i
# print(sum)


#slicing 

# [start=0 :stop-1:step =1]
# l = [10,20,30,40,50]



# print(l[1:4:1])

#methods in list like .append 

#1.   .append 

# l = [10,20,30,40,50]
# l.append(100)
# print(l)

#2. .extend()
# l1 = [10,20,30,40,50]
# l2 = [60,70,80]
# l1.extend(l2)
# print(l1)
#3.   .insert (index, value)

# l1.insert(1,100)
# print(l1)


#4.   .pop()

# l1 = [10,20,30,40,50]     koi specific value ko pop kar deta h string mai se 
# l1.pop(1)   jo bhi value pop karani h usko pop ke ander daal dena rehta h 
# print(l1)



 

#5.   .remove(element)

# l1  = [1,2,3,4,5,6,0]
# l1.remove(5)  # agar duplicate values hai tho first occurence remove 
# print(l1)

#6.   len()  -> list ki length bata dega
# l1 = [1,2,3,4,5,6,7,8,9] 
# print(len(l1))

#accept list element and reprint it 


#part 1 accept elements 

# n = int(input('enter the size of the list :'))
# l = []
# for i in range(n):
#     element = input(f"element {i} for your list: ")
#     l.append(element)

# print list element in reverse order 
#2. reverse a list without using slicing 

# l = [1,2,3,4,5]
# for i in range(5,0,-1):
#     print(i)

"""
# 40) Print positive and negative elements of an List
"""


l = [10,-9,20,30,-12,-15]
for i in l :
    if i<0:
        neg.append(i)
    else:
        pos.append(i)
print(neg)
print(pos)

#41) Print list in ascending or descending order
l = [10,20,30,40,50]
l.sort() 
print(l)