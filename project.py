# def calculator():

#     print("----Simple Calculator----")
# num1 = float(input('Enter num1: '))
# num2 = float(input('Enter num2: '))
# operator = input('Enter any operator(+,-,*,/): ')
# if operator=='+':
#     result = num1 + num2
# elif operator=='-':
#     result = num1 - num2
# elif operator=='*':
#     result = num1 * num2
# elif operator=='/':
#     if num2!=0:
#         result = num1/num2
#     else:
#         result = 'Division not possible,Error!'
# else:
#    result = 'Invalid Operator!'
# print('Result:',result)





#  (1) You’re given a string "PythonIsFun". Write code to:

# 	•	Print the string in reverse.
# 	•	Count how many vowels are in it.
# 	•	Convert it into a list of characters without using list() directly.
## a = 'PythonIsFun'
# b = a[::-1]
# print(b)
## a = 'PythonIsFun'
# v = 'aeiouAEIOU'
# c = 0
# for i in a:
#     if i in v:
#         c+=1
# print(c)
## a = 'PythonIsFun'
# c_l = []
# for i in a:
#     c_l.append(i)
# print(c_l)






#  (2) Write a program that finds all prime numbers between 10 and 50.

## for num in range(10,51):
#     prime = True
#     for i in range(2,num):
#         if num%i==0:
#             prime = False
#             break
#     if prime:
#         print(num)






#  (3) Print the following pattern using loops:
# *      
# **
# ***
# ****
# *****
##for i in range(1,6):
#     print("*" * i)




      