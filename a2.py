# import necessary packages
from abc import ABC, abstractmethod
#create a base class
class Animal(ABC):

    # abstract method
        # this method should be implemented by all sub-classes
        def move(self):
                pass
        
#subclasses
class human(Animal):
        
        def move(self):
                print("I can walk and run")

class snake(Animal):
        
        def move(self):
                print("I can rattle and crawl")

class dog(Animal):
        
        def move(self):
                print("I can bark and run")

class lion(Animal):
        
        def move(self):
                print("I can roar and run")

class chicken(Animal):
        
        def move(self):
                print("I can peck and fly")

#object creation
h = human()
h.move()

s = snake()
s.move()

d = dog()
d.move()

l = lion()
l.move()

c = chicken()
c.move()

