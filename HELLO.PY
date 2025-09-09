'''a = int(input("enter your number-"))
i = 1
while(i<=10):
    print(f"{a}*{i}=",a*i)
    i+=1'''
    
    
'''row=int (input("enter the no-"))
for i in range(row):
    for j in range(i):
         print("*",end=" ")
    print()'''
    
    
'''num=['bana','apple ','orange','king']   
for x in num:
     print(x)
     if x=='orange':
         print("braking loop")
         break'''
         
num=int(input("enter the no -"))
for i in range(num):
 for j in range (num,i,-1):
     print("*",end=" ")
 for m in range(j+1):
      print("#",end=" ")
 print()
    