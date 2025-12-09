# a = "!!Minecraft!!!!!!"
# print(len(a))
# print(a)
# print(a.upper())
# print(a.lower())
# print(a.rstrip("!"))
# print(a.replace("Minecraft","PUBG"))




# num = int(input("Enter the value of num: "))
# if (num<0):
#     print("num is negative")
# elif (num==0):
#     print("num is zero")
# else:
#     print("num is positive")




# name = 'AMESTER'
# for i in name:
#     print(i)
#     if (i=="E"):
#         print("something special")

        
# color = ["red","blue","green","yellow","black"]
# for colour in color:
#     print(colour)
#     for i in colour:
#         print(i)




# for R in range(69):
#     print(R)




# for S in range(10,1011):
#     print(S+7)




# for R in range(2,7,2):
#     print(R)




# i = int(input("Enter the number:"))
# while(i<=12):
#     i = int(input("Enter the number:"))
#     print(i)

# print("done with the loop")    




# count = 7
# while(count>=2):
#     print(count)
#     count=count-1




# for i in range(12):
#     if(i==10):
#         print("Skip the Iteration")
#         continue
#     print("5 x",i,"=",5*i)




# def calculateGmean(a, b):
#     mean=(a*b)/(a+b)
#     print(mean)
# calculateGmean(4, 5)
# calculateGmean(8, 9)


# def average(a,b):
#     average=(a+b)/2
#     print(average)
# average(7,8)
# average(6,6)


# if "Am" in "Aman":
#     print("Yes")
# if "ta" in "Aman":
#     print("Yes")
# else:
#     print("No")

# a=("My name is Aman Gupta\nI love to play cricket and badminton.")
# print(a)

# l = [11,45,1,2,4,6,1,1]
# print(l)
# l.append(69)
# l.sort()
# l.sort(reverse=True)
# l.reverse()
# print(l.index(6))
# print(l.count(1))
# l.insert(1,5)
# print(l)

# a=int(input())
# b=int(input())
# print(a+b)

# a = "Hello, World!"
# print(a[9])

# txt = "The best things in life are free!"
# if "free" in txt:
#   print("yeah")

# txt = "The best things in life are free!"
# if "expensive" not in txt:
#   print("nice it was not present")

# print(type(print))
# print(type(type))

# a = "10"
# b = 5
# print(a+str(b))
# print(int(a)+b)

# age = 36
# txt = f"My name is John, I am {age} years old"
# print(txt)

# print("*\n**\n***\n****\n*****")

# N, B = map(int, input().split())
# if N>=(10*B):
#     print("Yes")
# else:
#     print("No")

# price = 59
# txt = f"The price is {price:.2f} dollars"
# print(txt)

# print("Welcome to Python Pizza Deliveries!")
# size = input("What size pizza do you want? S, M or L: ")
# pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
# extra_cheese = input("Do you want extra cheese? Y or N: ")
# if size=='S':
#     bill=15
# elif size=='M':
#     bill=20
# elif size=='L':
#     bill=25

# if pepperoni=='Y' and size=='S':
#     bill+=2
# elif pepperoni=='Y' and size=='M' or "L":
#     bill+=3

# if extra_cheese=='Y':
#     bill+=1
#     print("Your final bill is $",bill)

# txt = "We are the so-called \"Vikings\" from the north."
# print(txt)

# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# print(thislist[2:5])

# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# print(thislist[-4:-1])

# thislist = ["apple", "banana", "cherry"]
# thislist[1] = "blackcurrant"
# print(thislist)

# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
# thislist[1:3] = ["blackcurrant", "watermelon"]
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist[1:2] = ["blackcurrant", "watermelon"]
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist.insert(1, "orange")
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# tropical = ["mango", "pineapple", "papaya"]
# thislist.extend(tropical)
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist.pop(1)
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist.clear()
# print(thislist)

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = []
# for x in fruits:
#   if "a" in x:
#     newlist.append(x)
# print(newlist)

# thislist = ["banana", "Orange", "Kiwi", "cherry"]
# thislist.sort(key = str.lower)
# print(thislist)

# def my_function(fname):
#   print(fname + " Refsnes")

# my_function("Emil")
# my_function("Tobias")
# my_function("Linus")

# def my_function(*kids):
#   print("The youngest child is",kids[2])
# my_function("Emil", "Tobias", "Linus")

# def my_function(**kid):
#   print("His last name is " + kid["lname"])
# my_function(fname = "Tobias", lname = "Refsnes")

# def my_function(food):
#   for x in food:
#     print(x)
# food = ["apple", "banana", "cherry"]
# my_function(food)

# def temp_conv(temp,unit):
#     if unit=="C":
#         return (temp*9/5) + 32
#     elif unit=="F":
#         return (temp-32)*5/9
#     else:
#         return None
# print(temp_conv(25,'C'))
# print(temp_conv(77,'F'))

# def is_str_password(password):
#     if len(password) <= 8:
#         return False
#     has_digit = False
#     has_lower = False
#     has_upper = False
#     has_special = False
#     for i in password:
#         if i.isdigit():
#             has_digit = True
#         elif i.islower():
#             has_lower = True
#         elif i.isupper():
#             has_upper = True
#         elif i in '!@#$%^&*':
#             has_special = True
#     return has_digit and has_lower and has_upper and has_special
# print(is_str_password("WeakPwd"))
# print(is_str_password("str0ngPwd!"))

# def factorial(n):
#     if n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# print(factorial(6))
   
# lst=[1,2,3,4,5,6,7,8,9,10,11,12]
# a=list(filter(lambda num:num%2==0,lst))
# print(a)

# num1,num2=input().split()
# set1={num1[0],num1[1],num1[2]}
# set2={num2[0],num2[1],num2[2]}
# if set1==set2:
#     print('True')
# else:
#     print('False')

# x,y=map(int,input().split())
# lst=[[x+2,y+1],[x+2,y-1],[x-2,y+1],[x-2,y-1],[x-1,y+2],[x+1,y+2],[x-1,y-2],[x+1,y-2]]
# def check(ls):
#     if 0<ls[0]<9 and 0<ls[1]<9:
#         return True
#     return False      
# a=list(filter(check,lst))
# print(len(a))


                        ## BINARY SEARCH ALGORITHM ##
# def bubble_sort(arr):
#     n=len(arr)
#     for passes in range(n):
#         for j in range(0,n-1-passes):
#             if (arr[j]>arr[j+1]):
#                 arr[j],arr[j+1] = arr[j+1],arr[j]
#     return arr
# unsorted_list=[5,4,3,2,1]
# sorted_list=bubble_sort(unsorted_list)
# print(sorted_list)


# // 2D lists //
# fruits=["apple","orange","banana","coconut"]
# vegetables=["gelery","carrots","potatoes"]
# meats=["chicken","fish","turkey"]
# groceries=[fruits,vegetables,meats]
# print(groceries)
# print(groceries[0]) 
# print(groceries[1][2])


# // same as above 2D lists //    // can be done for 2D tupple or {set} inside tupple //
# groceries=[["apple","orange","banana","coconut"],
#            ["gelery","carrots","potatoes"],
#            ["chicken","fish","turkey"]]
# for i in groceries:
#     for j in i:
#         print(j,end=" ")
#     print()


# // keypad //
# k_p=((1,2,3),
#      (4,5,6),
#      (7,8,9),
#      ("*",0,"#"))

# for r in k_p:
#     for c in r:
#         print(c,end=" ")
#     print()


# // Butterfly Pattern //
# n=5
# m=2*n-1
# for i in range(m):
#     for j in range(m):
#         if (i>=j and i+j<=m-1) or (j>=i and i+j>=m-1):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# // Pyramid Pattern //
# n=int(input())
# m=2*n-1
# for i in range(n):
#     for j in range(m):
#         if i+j>=n-1 and j-i<=n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# // Dictionary //
# capitals = {"USA":"Washington D.C.",
#             "India":"New Delhi",
#             "China":"Beijing",
#             "Russia":"Moscow"}

# print(capitals.get("India"))
# print(capitals.get("Japan"))   # will print none #

# capitals.update({"USA":"Detroit"})    # upadate can add new 'key:value' pair and can also change the existing value #
# print(capitals)                       
# capitals.update({"Germany":"Berlin"})
# print(capitals)

# capitals.pop("China")
# print(capitals)

# capitals.popitem()
# print(capitals)     # Removes the last item from the dictionary #
                  
# k=capitals.keys()   
# print(k)     # print all keys in the form of list #
# for i in k:
#     print(i)    # iterate over the keys #

# v=capitals.values()
# print(v)      # print all values in the form of list #
# for j in v:
#     print(j)     # iterate over the values #

# i=capitals.items()
# print(i)     # print all 'key:value' pairs in the form of 2D list of tuppels #
# for key,value in i:
#     print(f"{key}: {value}")

# a=dict(sape=4139, guido=4127, jack=4098)
# print(a)


                                ## Recursion ##
# def sum_digit(n):
#     if n==0:
#         return 0
#     return (n%10) + sum_digit(n//10)
# print(sum_digit(1234))

# def print_inc(n):
#     if n == 0:
#         return
#     print_inc(n - 1)
#     print(n)
# print_inc(5)

# def dec_num(n):
#     if n==0:
#         return 
#     print(n)
#     dec_num(n-1)
# dec_num(5)

# def sum_n(n):
#     if n==0:
#         return 0
#     return n + sum_n(n-1)
# print(sum_n(5))

# def fact(n):
#     if n<=1:
#         return 1
#     return n * fact(n-1)
# print(fact(5))

# def rev_str(n):
#     if n=="":
#         return ""
#     return rev_str(n[1:]) + n[0]
# print(rev_str("cba"))








