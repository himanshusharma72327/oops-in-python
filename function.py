# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def speak(self):
#         pass
# class Dog(Animal):
#     def speak(self):
#         return f"{self.name} barks in night"

# class Cat(Animal):
#     def speak(self):
#         return f"{self.name} meows afternoon"
# dog = Dog("dog")
# print(dog.speak())  

# cat = Cat("cat")
# print(cat.speak()) 


# class bird:
#     def intro(self):
#         print("it is a bird")
#     def flight (self) :
#         print("it is fly")
        
# class sparrow(bird):
#      def flight (self) :
#         print("sparrow is fly low hight")
        
# class ostrich(bird):  
#      def flight (self) :
#         print("it is fly not")
# bird=bird()
# sparrow=sparrow()
# ostrich=ostrich()
# print(bird.intro(),bird.flight())
# print(sparrow.intro(),sparrow.flight())

class phone:
    def sound(self):
        return " phone use calls"
class spaker:
    def sound(self):
        return " speaker use dancing"
system=[phone(),spaker()]
for system in system:
     print(system.sound())