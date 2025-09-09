# i=1
# while i <=5:
#  print('2' *i)
#  i+=1

# row=int(input("enter the no:"))
# for i in range(row):
#  for j in range(i):
#     print(j,end=" ")
#  print()
 
 
 
 
# class new:
#     a ="this is new class"
#     def pr(self):
#      print(new.a)
    
# n = new()
# print(n.a)
# print(n.pr())



# class car:#class
#    def __init__(self,n,g):#constructer
#       self.n = n  
#       self.g = True
#       print(n)
      
      
# car_1 =car(5333,False)
# print(car_1)
# class Employee:
#     def __init__(self, name, age, email, income):
#         self.name = name
#         self.age = age
#         self.email = email
#         self.income = income

#     def display_info(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Email:", self.email)
#         print("income:", self.income)

# employee1 = Employee("John Doe", 30, "john@example.com", 50000)

# employee1.display_info()





class fruit:
  def __init__(self,name,amount,rate):
    self.name=name
    self.amount=amount
    self.rate=rate
    
  def display__info(self):
    print("name:",self.name)
    print("amount:",self.amount)
    print("rate:",self.rate)
fruit1=fruit("apple","1kg",300)  
fruit2=fruit("mongo","2kg",200)
fruit1.display__info()
fruit2.display__info()    