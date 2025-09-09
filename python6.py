"""i =1
while(i<=4):
    j=1
    while(j<=4):
        if(i==2 or i==3 )and(j==2 or j==3):
            
           print(" ",end="")
        else:
            print("*",end="")
        j+=1
    print()"""
   
rows=5 
i=1
num=1
while i<= rows :
   j=1
   while j<=i:
      print(num,end="  ")
      num+=1
      j+=1
   print()
   i+=1