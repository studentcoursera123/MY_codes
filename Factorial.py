def Factorial(n):
    if n == 0:
        return 1
    
    return n*Factorial(n-1)

n = 100

print(Factorial(n))