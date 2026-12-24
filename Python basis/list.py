def coun(numbers):
    
    count = 0
    
    if numbers == 0:
        return 1
    
    while numbers > 0:
        if numbers % 2 == 0:
            count += 1
        numbers //= 10
            
    return count

print(coun(12234))            