#square pattern

for i in range(5):
    for j in range(5):
        print("*", end ="")
    print()    
    
#right triangle

for i in range(1,6):
    for j in range(i):
        print("*", end="")
    print()        
    
#inverted triangle    

for i in range(5,0,-1):
    for j in range(i):
        print("*", end="")
    print() 
    
#increasing number

for i in range(1,6):
    for j in range(1,i+1):
        print(j, end="")
    print()           
    
#Repeated number pattern 

for i in range(1,6):
    for j in range(i):
        print(i,end="")
    print()   
    
#pyramid pattern 
n = 5
for i in range(1, n+1):
    for j in range(n-i): 
        print(" ", end=" ")
    for k in range(2*i-1):
        print("*", end=" ")
    print()      
    
#inverted triangle            
n = 5
for i in range(n,0,-1):
    for j in range(n-i): 
        print(" ", end=" ")
    for k in range(2*i-1):
        print("*", end=" ")
    print() 
    
#diamond pattern
n = 3
for i in range(1, n+1):
    for j in range(n-i):
        print(" ", end=" ")
    for k in range(2*i-1):
        print("*", end=" ")  
    print()            
for i in range(n-1,0,-1):
    for j in range(n-i): 
        print(" ", end=" ")
    for k in range(2*i-1):
        print("*", end=" ")
    print()     
    
#repeated number in each row

for i in range(1,6):
    for j in range(i,6):
        print(j,end=" ")
    print()    
    
#Floyds tri 
a = 1
for i in range(1,6):
    for j in range(i):
        print(a, end=" ")
        a += 1
    print()   
    
#0 , 1 tri
for i in range(1,6):
    for j in range(i):
        print((i+j) % 2 , end=" ") 
    print()              