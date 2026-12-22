# numbers=[25,10,45,30,15]
# small=numbers[0]
# for i in numbers:
#     if i < small:
#         small=i
# print(small)
# numbers=[10,25,5,40,30,15]
# largest=float('-inf')
# second=float('-inf')
# third=float('-inf')
# for i in numbers:
#     if i > largest:
#         third=second
#         second=largest
#         largest=i
#     elif i > second:
#         third=second
#         second=i
#     elif i > third:
#         third = i
# print(third)
# numbers=[10,20,10,30,20,10,40]
# frequency={}
# for i in numbers:
#     if i in frequency:
#         frequency[i]+=1
#     else:
#         frequency[i]=1
# print(frequency)
# numbers=[10,20,10,30,20,40,30,50]
# result={}
# for i in numbers:
#     if i in result:
#         result[i] +=1
#     else:
#         result[i] = 1
# for i in result:
#     if result[i]>1:
#         print(i)
# numbers=[0,1,0,3,12]
# result=[]
# for i in numbers:
#     if i !=0:
#         result.append(i)
# for i in numbers:
#     if i == 0:
#         result.append(i)
# print(result)
# numbers=[10,15,20,25,30,35]
# even=[]
# odd=[]
# for i in numbers:
#     if i % 2 == 0:
#         even.append(i)
#     else:
#         odd.append(i)
# print(even)
# print(odd)
# list1=[10,20,30,40,50]
# list2=[30,40,60,70]
# common=[]
# for i in list1:
#     if i in list2 and i not in common:
#         common.append(i)
# print(common)
# sentence="Python is easy  to learn"
# words=sentence.split()
# longest=" "
# for word in words:
#     if len(word) > len(longest):
#         longest=word
# print(longest)
# sentence="Python is easy to learn"
# count=0
# for i in sentence:
#     if i == " ":
#         count += 1
# print(count + 1)
text="Programming"
frequency={}
for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] =1
most_frequent=""
h