# n=5
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end="")
#     for j in range(1,i+1):
#         print(j,end="")
#     for j in range(i-1,0,-1):
#         print(j,end="")
#     print()
# data={
#     "A":45,
#     "B":78,
#     "C":62,
#     "D":90}
# highest_key=max(data,key=data.get)
# print(highest_key)
dict1={"a":10,"b":20}
dict2={"c":30,"d":40}
merged=dict1.copy()
merged.update(dict2)
print(merged)