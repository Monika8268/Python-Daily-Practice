#count example - To find vowels,consonants
a = input("Enter the Word:")

def coun():

    count = 0
    for ch in a:
        if ch.lower() in 'aeiou':
            count += 1   
        
    print(f'Total Vowels in given word: {count}') 

#To find consonants too
def conson():

    vow_count = 0
    cons_count = 0
    for i in a:
        if i.lower() in 'aeiou':
            vow_count +=1
        elif i.isalpha():
            cons_count +=1
    print(f'Vowels: {vow_count}')
    print(f'Consonants: {cons_count}')                  
    
#to count upper case and lower case letters    
def case():
   
    up_count = 0
    low_count = 0 
    for i in a:
        if i in "AEIOU":
            up_count += 1    
        elif i in "aeiou":
            low_count += 1
        
    print("Upper letter vowels:", up_count) 
    print("Lower letter vowels:", low_count)

conson()
coun()
case()