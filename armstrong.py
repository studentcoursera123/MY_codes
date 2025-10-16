def armstrong(n):
    if n == 0:
        return 0
    digit = n % 10
    return digit**3 + armstrong(n//10)

n = 55
if armstrong(n) == n:
    print(True)
else:
    print(False)