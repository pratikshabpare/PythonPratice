# words=["apple","ant","bat","ball","cat"]
# result={}
# for word in words:
#     first_letter=word[0]
#     if first_letter not in result:
#         result[first_letter]=[]
#     result[first_letter].append(word)
# print(result)
# dict1={"a":10,"b":20,"c":30,"d":40}
# dict2={"a":10,"b":25,"c":30,"e":50}
# common={}
# for key in dict1:
#     if key in dict2 and dict1[key]==dict2[key]:
#         common[key]=dict1[key]
# print(common)
# text="python"
# reverse=""
# for i in range(len(text) -1,-1,-1):
#     reverse =reverse+ text[i]
# print(reverse)
# numbers=[25,10,40,5,30]
# small=numbers[0]
# large=0
# for i in numbers:
#     if i < small:
#         small=i
#     if i > large:
#         large=i
# print(small)
# print(large)
# text="madam"
# reverse=""
# for i in range(len(text)-1,-1,-1):
#     reverse=reverse+text[i]
# print(reverse)
# if text == reverse:
#     print("PAlindrom")
# else:
#     print("not ")
# str1="listen"
# str2="silent"
# if sorted(str1) == sorted(str2):
#     print("Anagram")
# else:
#     print("Not anagram")
# numbers=[10,20,10,30,20,40]
# unique=[]
# for num in numbers:
#     if num not in unique:
#         unique.append(num)
# print(unique)
# numbers=[1,2,2,3,1,2,4]
# frequency={}
# for num in numbers:
#     if num in frequency:
#         frequency[num]+=1
#     else:
#         frequency[num]=1
# for key,value in frequency.items():
#     print(key,":",value)
# list1=[1,2,3,4,5]
# list2=[3,4,5,6,7]
# result=[]
# for num in list1:
#     if num in list2 and num not in result:
#         result.append(num)
# print(result)
numbers=[0,1,0,3,12]
result=[]
for num in numbers:
    if num != 0:
        result.append(num)
print(result)
zeros=len(numbers)-len(result)
for i in range(zeros):
    result.append(0)
print(result)
