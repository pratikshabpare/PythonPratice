# find the  first  repeated element in  a list
numbers=[10,20,30,40,20,50,10]
seen=set()
for num in  numbers:
    if num  in  seen:
        print("First repeated element:",num)
        break
    else:
        seen.add(num)