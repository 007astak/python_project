set1={1,2,3}
set2={3,4,5}
union_set=set1 | set2
print(union_set)
intersection_set=set1 & set2
print(intersection_set)

difference_set=set1 - set2
print(difference_set)

symetricdifference_set=set2.symmetric_difference(set1)
print(symetricdifference_set)

set1.add(45)
print(set1)
set1.discard(1)
print(set1)
set1.remove(45)
print(set1)
set1.add(1)
print(set1)

print(len(set1))

set1.clear()
print(set1)

if len(set1)<1:
    print("set1 is empty")
else:
    print(set1 is not empty)   

print(max(set2))
print(min(set2))

sum1=0
for i in set2:
    sum1=sum1+i
print(sum1)    

set2.update({6,7,9})
print(set2)
