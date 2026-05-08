#1
# from utils import *
#
# x = 113
# y = "Maksim"
# z = [1,2,3,1,4,5,1,3,5,6,2,4,7,2,8,3]
#
# isPrime(x)
# print()
# print(sliceWord(y))
# print()
# print(remDuplicates(z))
import os.path
import random

#2
# from math import *
# from random import *
# import os
#
# num1 = randint(1,100)
# num2 = randint(1,100)
#
# print("Finding hypotenuse of triangle with random sides: ")
# print(f"Num1:{num1}")
# print(f"Num2:{num2}")
# hyp = sqrt(pow(num1,2) + pow(num2,2))
# print(f"Hypotenuse:{hyp} ")
#
# file_name = "result.txt"
#
# if os.path.exists(file_name):
#     print("File already exists:",file_name)
# else:
#     print("File doesn't exist. Creating it...")
#     with open(file_name,"w") as f:
#         f.write(f"Hypotenuse: {hyp}\n")
#     print("File created successfully.")

#3

# def add(a, b):
#     return a + b
#
# assert add(2, 3) == 5
#
# assert add(2, 3) == 6,"Incorrect!"
#
# assert add(0, 0) == 0
#
# assert add(-1, 1) == 0

#4

# def my_decorator(func1):
#     def wrapper():
#         print("Before Function execution")
#         func1()
#         print("After Function execution")
#     return wrapper
#
# def my_decorator(func2):
#     def wrapper():
#         print("Before Function execution")
#         func2()
#         print("After Function execution")
#     return wrapper
#
# @my_decorator
# def func1():
#     print("Hello,how are you?")
#
# @my_decorator
# def func2():
#     print("Hello,i'm fine and you?")
#
# func1()
# print()
# func2()

#5

