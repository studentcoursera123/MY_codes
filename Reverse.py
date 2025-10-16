def reverseNumber(n, rev = 0):
    
    rev = 0
    while n >0:
        digits = n%10
        rev = rev*10 + digits
        n = n//10
    return rev
n = 12345

print(reverseNumber(n))    
    

        
    

    
