# text="programming"
# result=""
# for ch in text:
#     if ch not in result:
#         result +=ch
# print(result)
# two strings are anagrams 
# text1="listen"
# text2="silent"
# if sorted(text1)==sorted(text2):
#     print("Anagrams")
# else:
#     print(" Not anagram")
# text="hello world python"
# words=text.split()
# result=[]
# for word in words:
#     result.append(word[::-1])
# print(" ".join(result))\
# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     # def study(self):
#     #     print("Student is studying")
# student1=Student("Pratiksha",23)
# print(student1.name)
# print(student1.age)
# class Father:
#     def house(self):
#         print("Father's house")
# class Son(Father):
#     pass
# s=Son()
# s.house()
# class BankAccount:
#     def __init__(self,balance):
#         self.__balance=balance
#     def get_balance(self):
#         return self.__balance
#     def deposit(self,amount):
#         self.__balance +=amount
# account=BankAccount(5000)
# print(account.get_balance())
# account.deposit(1000)
# print(account.get_balance())
# from abc import ABC,abstractmethod
# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# dog=Dog()
# dog.sound()
# class Animal:
#     def sound(self):
#         print("Animal makes sounf")
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# d=Dog()
# d.sound()
# class Calculator:
#     def add(self,a,b=0):
#         return a+b
# c=Calculator()
# print(c.add(10))
# print(c.add(10,20))
# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def __str__(self):
#         return f"Name:{self.name},Age:{self.age}"
# s1=Student("Pratiksha",23)
# print(s1)
# square=lambda x:x*x
# print(square(5))
# numbers=[1,2,3,4,5,6]
# def is_even(x):
#     return x % 2 == 0
# result=filter(is_even,numbers)
# print(list(result))
from functools import reduce
numbers=[1,2,3,4]
# result=reduce(lambda x,y:x+y,numbers)
# print(result)
# def add(x,y):
#     return x+y
# result=reduce(add,numbers)
# print(result)
# numbers=[1,2,3,4,5,6,7,8]
# squares=[num * num for num in numbers if num % 2 == 0]
# print(squares)
# numebers=[1,2,3,4,5]
# cube=[num ** 3 for num in numbers]
# print(cube)
# numbers=[1,2,3,4,5]
# squares={}
# for num in numbers:
#     squares[num]=num*num
# print(squares)
# numbers=[1,2,3,4,5]
# squares={num:num**3 for num in numbers}
# print(squares)
# Set comprehension
# numbers=[1,2,3,4,4,5]
# squares={num for num in numbers}
# print(squares)
# numbers=[1,2,3,4,5,6]
# squares={num * num for num in numbers if num % 2 ==0}
# print(squares)
# numbers=[10,20,30]
# iterator=iter(numbers)
# print(next(iterator))
# print(next(iterator))
# def numbers():
#     yield 1
#     yield 2
#     yield 3
# for i in numbers():
#     print(i)
# def numbers():
#     return [1,2,3]
# print(numbers())
# def add(*args):
#     total=0
#     for num in args:
#         total +=num
#     return total
# print(add(10,20))
# print(add(10,20,30))
# import math
# print(math.sqrt(25))
# print(math.factorial(5))
# import Calulator
# emp=Calulator.add(10,20)
# print(emp)
# import copy 
# original=[[1,2],[3,4]]
# shallow=copy.copy(original)
# shallow[1][0]=50
# print(original)
try:
    a=10
    b=0
    print(a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")