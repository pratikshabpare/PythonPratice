# text="pythom"
# reverse=""
# for i in  text:
#     reverse=i+reverse
# print(reverse)
# num=121
# original=num
# reverse=0
# while num > 0:
#     digit=num % 10
#     reverse=reverse * 10+digit
#     num=num//10
# print(reverse)
# if reverse==original:
#     print("Palindrome")
# else:
#     print("Not palindrome")
# num=1234
# sum=0
# while num > 0:
#     digit=num % 10
#     sum=sum+digit
#     num=num//10
# print(sum)
# num=12345
# count=0
# while num > 0:
    
#     count=count+1
#     num=num //10
# print(count)
# num=5
# fact=1
# while num > 0:
#     fact=fact * num
#     num=num-1
# print(fact)
n=7
# count=0
# if n <=1:
#     print("Not Prime")
# else:
#     for i in range(2,n):
#         if n % i == 0:
#             count=count+1
#     if count == 0:
#         print("Prime")
#     else:
#         print("Not prime")   
# numbers=[12,45,7,89,23]
# largest=0
# for i in numbers:
#     if i > largest:
#         largest=i
# print(largest)
# num=[12,45,7,89,23]
# smallest=num[0]
# for i in num:
#     if i < smallest:
#         smallest=i
# print(smallest)
# numbers=[1,2,3,2,4,1,5]
# a=[]
# for i in numbers:
#     if i not in a:
#         a.append(i)
# print(a)
# text="banana"
# fequency={}
# for ch in text:
#     if ch in fequency:
#         fequency[ch]=1
#     else:
        
# # 
# numbers=[0,5,0,3,8,0,2]
# a=[]
# for i in numbers:
#     if i != 0:
#         a.append(i)
# for i in numbers:
#     if i == 0:
#         a.append(i)
# print(a)
# numbers=[1,2,3,5,6]
# n=6
# acutal=n*(n+1)//2
# total=0
# for i in numbers:
#     total=total+i
# expected=acutal-total
# print(expected)
# numbers=[1,2,2,3,1,2,4]
# frequency={}
# for i in numbers:
#     if i in frequency:
#         frequency[i]=frequency[i]+1
#     else:
#         frequency[i]=1
# for key,value in frequency.items():
#     print(key,"occurs",value,"times")
# num=[0,5,0,3,8,0,2]
# list1=[]
# for i in num:
#     if i != 0:
#         list1.append(i)
# for i in num:
#     if i ==0:
#         list1.append(i)
# print(list1)
# num=[0,5,0,3,8,0,2]
# index=0
# for i in range(len(num)):
#     if num[i] != 0:
#         num[index]=num[i]
#         index +=1
# while index < len(num):
#     num[index]=0
#     index += 1
# print(num)
# numbers=[12,35,1,35,10,34,1]
# largest=numbers[0]
# secondlargest=numbers[0]
# for i in numbers:
#     if i > largest:
#         secondlargest=largest
#         largest=i
#     elif i < largest and i > secondlargest:
#         secondlargest=i
# print(secondlargest)
# sentence="python is easy and python  is powerful"
# frequency={}
# for i in sentence.split():
#     if i in frequency:
#         frequency[i] +=1
#     else:
#         frequency[i]=1
        
# print(frequency)
# list1=[10,20,30,40,50]
# list2=[30,40,60,70,80]
# for i in list1:
#     if i in list2:
#         print(i)
# numbers=[10,30,20,40,50]
# is_sorted=True
# for i in range(len(numbers)-1):
#     if numbers[i] > numbers[i+1]:
#         is_sorted=False
#         break
# if is_sorted:
#     print("List is sorted")
# else:
#     print("List is not sorted")
# numbers=[4,2,4,3,2,4,5,2,2]
# frequency={}
# for i in numbers:
#     if i in frequency:
#         frequency[i] +=1
#     else:
#         frequency[i] =1
# most_frequent=numbers[0]
# highest_count=0
# for i in frequency:
#     if frequency[i]> highest_count:
#         highest_count=frequency[i]
#         most_frequent=i
# print(most_frequent)
# dict1={'a':10,'b':20,'c':30}
# dict2={'b':5,'c':15,'d':40}
# result={}
# for key in dict1:
#     result[key]=dict1[key]
# for key in dict2:
#     if key in result:
#         result[key] += dict2[key]
#     else:
#         result[key] = dict2[key]
# print(result)
# list1=[10,20,30,40]
# list2=[10,20,30,40]
# if len(list1) != len(list2):
#     print("List are not equal")
# else:
#     print("List are equal")
numbers=[4,5,1,2,1,4,5,6]
for i in numbers:
    count = 0
    for j in  numbers:
        if i == j:
            count +=1
    if count == 1:
        print(i)
        break