class car:
    def __init__(self,brand,speed):
        self__brand=brand
        self__speed=speed


class cat:
    def speak(self):
        print("meow")
class dog:
    def speak(self):
        print("woof")
animals=[cat(),dog()]

for animal in animals:
    animal.speak()
