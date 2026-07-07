def add(x,y):
    return(x+y)

add_lamda=lambda x,y:x+y
print(add_lamda(2,3))

print(add(2,3))

numbers=[1,2,3,4]
sqared=list(map(lambda x:x**2,numbers))
print(sqared)

cube=list(map(lambda x:x**3,numbers))
print(cube)

# even in a list
even_numbers=list(filter(lambda x:x%2==0 ,numbers))
print("total even",len(even_numbers))
#  odd in list
odd_numbers=list(filter(lambda x:x%2!=0 ,numbers))
print("total odd",len(odd_numbers))

a=[1,2,3,4,5]
b=[6,7,8,9,10]
list_add=list(map(lambda x,y:x+y,a,b))
print(list_add)

my_tuple=(55,66,44,22,67,80,1,3)
l=list(my_tuple)
k=sorted(l,key=lambda y:y)
print(k)




# import functools
# product= reduce(lambda x,y:x*y,numbers)
# print(product)

a=lambda x,y:print(x+y)
a(4,5)

