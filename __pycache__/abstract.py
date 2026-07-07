from abc import ABC, abstractmethod
class animal(ABC):
    @abstractmethod
    def speak(self):
        pass
class dog(animal):
    def speak(self):
        print("woof")
d=dog()
d.speak()

import re
text="i love learning python"
parten= r"python"
match=re.search(parten,text)
if match:
    print(parten,"found")


        