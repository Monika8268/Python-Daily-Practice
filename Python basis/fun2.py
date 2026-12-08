#args,kwargs
def mult(*number):
    total = 1
    
    for x in number:
        total *= x
        
    return total

print(mult(2,4)) 
print(mult(90,2,2))  

#higher order functions
 
