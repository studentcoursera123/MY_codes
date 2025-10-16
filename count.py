#Using Iterative approach 
'''def countDigits(n):
    count = 0
    if n ==0:
        return 1
        
    while n != 0:
        n = n//10
        count += 1
    return count    
            
n = 1111111111111
print(countDigits(n)) '''

#Using Recursion 
'''def countDigitsRec(n):
    # Base case
    if n == 0:
        return 0
    return 1 + countDigitsRec(n // 10)
n = 111111111111
print(countDigitsRec(n))'''

#Using logarithmic approach 

'''import math

def countDigits(n):
    
    if n == 0:
        return 1
    
    return int(math.log10(abs(n))) +1

n = 12345
print(countDigits(n))'''

#using string conversion

'''def countDigitsStr(n):
    return len(str(abs(n)))
n = 1111111
print(countDigitsStr(n)) '''


