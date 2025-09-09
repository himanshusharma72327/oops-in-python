'''x  = 1
while(x<2):
    y = 1
    print(f"this is inner loop{x}")
    while(y<=2):
        print(f"this is outer loop{y}")
        y+=1
    x+=1'''
    
    
    
'''x=int(input("enter the no-"))
if  x%2==0 :
    print(x,"it is divisile by 2 ")
elif x%7==0 :
    print(x,"it is divisible by 7")
else:
    print(x,"it is not divisibe")   '''
    
    
'''num=int(input("enter the no-"))
for i in range (num):
 for j in range(i):
     print("*",end=" ")
 print()'''
  
'''n=[2,23,23,3,234,234] 
total =sum(n)
print("sum:",total)'''

'''for i in range(1,101):
    if i%3==0:
        print(i,end=" ")'''
       

'''age=int(input("enter the age:"))
if age < 16:
    print(age,"it is child")
elif age < 20:
    print("teen person")
else:
    print("adult person ")'''
        
        
a,b=0,1
for _ in range(10):
    print(a,end=" ") 
    a,b=b,a+b 