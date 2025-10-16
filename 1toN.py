"""def Numbers(n):
    if n == 0:
        return
    print(n, end =" ")
    Numbers(n - 1)
    
    
n =10
Numbers(n)"""

def Numbers(n):
    
    if n == 0:
        return
    
    for i in range (1,n+1):
        print (i)
        
n = 10
Numbers(n)