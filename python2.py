x=int(input("enter the year -"))
if x%100==0 and x%400==0:
    print("it is leap year")
elif x%4==0 and x%100!=0:
    print("it is leap year")
else:
    print("it is not a leap year")    
        
    
