a = int(input("Input the first number : "))

b = int(input("Input the second number : "))

c = int(input("Input the third number : "))

if (a >= b and a <= c) or (a <= b and a >= c):
    
    print("Median :", a)
    
elif (b >= a and b <= c) or (b <= a and b >= c):
    
    print("Median :", b)
else:
    
    print("Median :", c)