'''def divisors(n):
    
    result = []
    
    for i in range(1, n+1):
        if n%i == 0:
            result.append(i)
    return result'''

def print_divisors(n, i=1):
    if i > n:           # Base case: stop when i > n
        return
    if n % i == 0:      # Check if i divides n
        print(i)
    print_divisors(n, i + 1)       
n = 12
print(print_divisors(n))        