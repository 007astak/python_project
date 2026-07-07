a=3             #integer
b=10.4          #float
c="Unacademy"   #string
d=False

# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b)
# print(a%b)
# print(a**b)
# X=int(input("enter the age "))
# #X = 10
# if X>=18 and X<21:
#     print("X is eligible only for voting")
# elif X>=21:
#         print("X is eligible for voting and contest in election")
# else:
#      print("X is not eligible for voting ")


# a=10
# b=27
# c=6
# if a>b and a>c:
#     print("a is greater")
# elif b>a and b>c:
#     print("b is greater")    
# else:
#     print("c is greater")    

# x=int(input("enter a number"))
# if (x % 2 == 0 and x % 4 ==0):
#       print("x is divisible by 2 and 4 ")
# elif (x % 2 == 0 and x % 4 !=0):
#      print('x is divisible by 2 and not by 4') 
# else:
#      print("x is nit divisible by 2 or 4")


# x=12
# if (x % 3 == 0 and x % 4 ==0):
#       print("x is divisible by 3 and 4 ")
# elif (x % 3 == 0 and x % 4 !=0):
#      print('x is divisible by 3 and not by 4') 
# elif (x % 3 != 0 and x % 4 ==0):
#      print('x is divisible by 4 and not by 3')
# else:
#      print("x is nit divisible by 3 or 4")

# x=int(input("enter a number"))
# if x>0:
#     print("x is postive number")
# elif x==0:
#    print("x is 0")    
# else:
#     print("x is negetive")   


# for i in range(10,26):
#     print(i,end=",")

# x=0
# for i in range(1,6):
#    x=x+i
# print(x)



# for i in range(1,11):
#     j=x*i
#     print(j,end=" ")
# x=str('1234567890')
# y=0
# #print(len(x))
# for i in x:
#     y=y+1
# print(y)    
    
# for i in range(-10,0):
#     print(i,end=" ")
# print("done")
         

# a=0
# while a<11:
#     print (a,end=" ")
#     a=a+1   

# a=int(input("enter a number"))
# b=0
# x=0
# while b<a+1:
#         x=x+b
#         b=b+1

# print(x)

# a=int(input("enter a number"))
# x=1
# while x<11:
#     print((a*x),end=(" "))
#     x=x+1
# a=input("enter a number")
# x=0
# while x<len(a):
#         print(a[x],end=" ")
#         x=x+1

# a=int(input("enter a number"))
# x=0
# while a>0:
#      a=a//10
#      x=x+1
# print(x)

# i=1
# for i in range(1,11):
#     print('*'*i)    
#     i=i+1

# a=int(input("enter a number"))
# b=0
# while a>0:
#     a=a//10
#     b=b+1
#     print(a)


# greeting="Hello"
# name="susanta"
# x= greeting+","+name
# print(x)
        
# text="Hello world"
# print(text.upper())
# print(text.replace("world","python"))

# name="alice"
# age=25
# loc='Bengaluru'
# message=f"my name is {name} and I am {age} years old and my location is {loc}"
# print(message)

# fruits=['apple','banana','grape','jackfruit']
# print(fruits[0])
# print(fruits[1])
# print(fruits[2])
    
# numbers=[1,2,3,4,5]   
# print(numbers[0]) 
# print(numbers[2]) 
# print(numbers[4]) 
# print(numbers[0:5])
      
# square=[x**2 for x in range(5)]
# print(square)

# numbers=[2,9,1,5]
# numbers.sort()
# print(numbers)
# numbers.reverse()
# print(numbers)

# L1=[12,12.5,"uncodemy",True]
# print(L1[2][3])
# print(len(L1))

# if len(L1)<1:
#     print("List is empty")
# else:
#     print("length of list is ",len(L1))   

# L1[1]=200
# print(L1)
# L1.append(600)
# print(L1)
# L1.insert(2,300)
# print(L1)

# print(L1[1:6:2])
# print(L1)
# print(L1[::-1])
# L1.remove(600)
# print(L1)
# L1.remove(L1[0])
# # print(L1)
# L1=[12,20,40,60,80,100]
# s=sum(L1)
# avg=s/len(L1)
# print("sum is", s)
# print("average is", avg)
# min=min(L1)
# max=max(L1)
# print("minimum number is ",min)
# print("maximum number is ",max)

# product=1
# for i in L1:
#     product=product*i
# print("product of all element", product)    

# even=0
# odd=0
# for i in L1:
#     if i%2 == 0:
#           even=even+1
#     else:
#          odd=odd+1
# print("total even numbers in L1",even)              
# print("total odd numbers in L1",odd)

# # L1.reverse()
# print(L1)
# print(L1[::-1])
# L1.sort()
# print(L1)
# L2=L1
# print(L2)
# L3=L1+L2
# print(L3)

my_tuple=(1,2,3,"apple",True,30,50,100)
print(my_tuple)
print(my_tuple[3])

x=(3,)
print(x)
x=(5,6)
print(x)
repeat=my_tuple*2
print(repeat)
# slicing=
print(my_tuple[1:8:2])

print(x,my_tuple)
print(my_tuple[::-1])

print(len(my_tuple))

t=(16,17,True,"name")
a,b,c,d=t
print(a)
print(b)
print(c)
print(d)

# swapp
t1=(16,17,True,"name")
t2=(4,True,"man",6)
t1,t2=t2,t1
print(t1)
print(t2)

# nested tuple
t=((1,2,3),(4,5,6),(7,8,9))
print(t[0])
print(t[1])
print(t[2])
print(t[1][1])