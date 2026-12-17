# check positive/negative and even/odd

num = int(input("enter a number: "))

if num > 0:
    
    print("positive") 
    
elif num < 0:
    
    print("negative")
    
else:
    
    print("zero")

if num % 2 == 0:
    
    print("Even")
    
else:
    
    print("Odd")


# factorial using for loop

n = int(input("enter n : "))

if n < 0:
    print("factorial not defined for negative numbers")
else:
    fact = 1
    for i in range(1,n+1):
        
        fact = fact* i
    print("factorial:",fact)


# fibonacci series


terms = int(input("enter terms : "))
a = 0
b = 1
for i in range(terms):
    
    print(a, end=" ")
    c = a + b
    a = b
    b = c
print()


# prime number check

p = int(input("Enter number : "))

if p <= 1:
    print("not prime")
else:
    is_prime = True
    
    for i in range(2, p // 2 + 1): 
        
        if p % i == 0:
            
            is_prime = False
            
            break
            
    if is_prime:
        
        print(p, "is prime")
        
    else:
        
        print(p, "is not prime")
        