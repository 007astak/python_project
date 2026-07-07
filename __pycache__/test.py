# a=int("20",3)
# print(a)

# b="9"
# c=4
# print(b*c)
# print("3"*4)

list1=[1,2,3,4]
# list1=[i*i for i in list]
list2=[]
for i in list1:
    list2.append(i**2)    
list3=list(map(lambda x:x**2,list1))                
    
print(list1)
print(list2)  
print(list3)

squared_list=[x*x for x in list1]
print(squared_list)
list1.reverse()
print(list1)
