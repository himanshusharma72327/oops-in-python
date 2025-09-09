# num1=float(input("enter the first no:"))
# num2=float(input("enter the secnd no:"))
# add=num1+num2
# print("add:",add)
# sub=num2-num1
# print("sub:",sub)
# multiply=num1*num2
# print("multiply:",multiply)   
# divison=num1/num2
# print("divi",divison)


# jodna = lambda x, y: x + y
# result = jodna(3, 6)
# print(result)  




# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2,int(n**0.5) +1):
#         if n % i == 0:
#             return False
#     return True

# prime = list(filter(is_prime,range(100)))
# print(prime)
             
             
# class cal:
#     def __init__(self,a,b) :
#      self.a=a
#      self.b=b
#      def add(self):
#         return  self.a+self.b
#      def sub(self):
#          return self.a-self.b
#      def multiply(self):
#         return self.a*self.b
#      def div(self):
#          return self.a/self.b
# calc=cal(20,4)
# print("addtion", calc.add())     
# print("sub:", calc.sub())  
# print("multiply:",calc.multiply()) 
# print("div:",calc.div())  
    
    
class car:
    def __init__(self,model,brand) :
      self.model=model
      self.brand=brand
      
    def show_detail(self):
      print(f"car brand:{self.model},  model:{self.brand}")   
car1 = car("toyata"  ,"fortuner") 
car2 =car("safari"  ,"swift dezire")
car3= car("kia","saltos") 

car1.show_detail()
car2.show_detail()
car3.show_detail()