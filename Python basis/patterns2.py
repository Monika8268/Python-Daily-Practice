#Hallow square
n = 5
for i in range(n):
    for j in range(n):
        
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()   
    
#Hallow tri
n = 5
for i in range(1, n+1):
    for j in range(1,i+1):
        
        if j==1 or j==i or i==n:
            print("*", end=" ")
        else:
            print(" ",end = " ")
    print()                           

#Butterfly
n=3
for i in range(1,n+1):
    for j in range(i):
        print("*", end = " ")
    for j in range(2*(n-i)):
        print(" ", end = " ")
    for j in range(i):
        print("*", end = " ")
    print()            
for i in range(n-1, 0, -1):
    for j in range(i):
        print("*", end = " ")
    for j in range(2*(n-i)):
        print(" ", end = " ")
    for j in range(i):
        print("*", end = " ")
    print()  
    
#Pyramid number pattern

n = 5
for i in range(1,6):
    for j in range(n-i):
        print(" ", end = " ")
    for j in range(1,2*i):
        print(j, end=" ")
    print()            

#Hallow pyramid
n = 5

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end=" ")

    for j in range(2 * i - 1):
        if j == 0 or j == 2 * i - 2 or i == n:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()













































































































































































































