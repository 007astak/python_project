class A:
    a=23
class B(A):
    b=24
class C(B):
    c=55
obj=C
print(obj.c)
print(obj.b)
print(obj.a)        

class dog:
    def speak(self):
        print("dog barks")
class mamal(dog):
    def speak(self):
        print("mamal barks")
class animal(mamal):
     def speak(self):
         print("animal barks")
obj=animal()
obj.speak()
obj.speak()
obj.speak()                     