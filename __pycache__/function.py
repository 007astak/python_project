def greet(name):
    return "hello,"+name
print(greet("alice"))
print(greet('25'))

def m():
    print("my name is susanta")
def m1(a,b):
    print(a+b)
def mul(a,b):
    print(a*b)
def diff(a,b):
    print(a-b)  
def devide(a,b):
    print(a/b)      
        
m()
m1(3,5)
mul(4,5)
diff(200,100)  
devide(40,8)  

def even(a,b):
    for i in range(a,b):
        if i%2==0:
           print(i,end=" ")
           
even(1,9)           

def max(a,b,c):
    if a>b and a>c:
        print("maximun is ",a)      
    elif b>a and b>c:
        print("maximum is ",b)
    else: print("maximum is ",c)    

max(10,20,30)   

list=[1,2,3,4,5]
def sum():
    total=0
    for i in list:
        total=total+i
        print(total)
sum()

list=[1,2,3,4,5]
def into():
    total=1
    for i in list:
        total=total*i
        print(total)
into()

def fact(n):
    result=1
    for i in range(1,n+1):
        result=result*i
        print(result)        
    
x=int(input("enter a number:"))
fact(x) 

list=[1,2,3,4,5,6,7,8,9,10,12]
def even1():
    for i in list:
        if i%2==0:
          print(i,"is even")


even1()