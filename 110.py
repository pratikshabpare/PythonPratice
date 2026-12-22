# numbers=[1,2,4,5]
# n=5
# expected=n*(n+1)//2
# actual=sum(numbers)
# missing=expected-actual
# print(missing)
# text="programming"
# frequenc={}
# for i in text:
#     if i in frequenc:
#         frequenc[i] +=1
#     else:
#         frequenc[i] =1
# print(frequenc)
# numbers=[1,2,3,2,4,5,1,6]
# fount=[]
# for i in numbers:
#     if i not in fount and numbers.count(i)>1:
#         fount.append(i)
# print(fount)
# text="aabbcddee"
# result=[]
# for i in text:
#     if text.count(i)==1:
#         result.append(i)
#         break
# print(result[0])
# text1="listen"
# text2="silent"
# if sorted(text1)==sorted(text2):
#     print("Anagram")
# else:
#     print("Not anagram")
# text="Programming"
# seen=set()
# for i in text:
#     if i in seen:
#         print(i)
#         break
#     else:
#         seen.add(i)
numbers=[1,3,2,3,4,3,2,2,2]
result=[]
for i in numbers:
    if i in result:
        result[i]+=1
    else:
        result[i]=1
most_frequent=max(result,key=result.get)