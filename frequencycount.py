numbers=[4,2,7,2,4,2,9,4,2]
frequency={}
for i in numbers:
    if i in frequency:
        frequency[i] +=1
    else:
        frequency[i] = 1
most_frequenct=None
max_count=0
for i ,count in frequency.items():
    if count > max_count:
        max_count=count
        most_frequenct=i
print("Most frequent element:",most_frequenct)
print("Frequency:",max_count)