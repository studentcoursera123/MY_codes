#checking for a number 
'''def palindrome(n):
    
    original = n
    reversed = 0
    
    while n>0:
        digit = n%10
        reversed = reversed*10 + digit 
        n = n//10
    return original == reversed

num = 123321
if palindrome(num):
    print(f"{num} is a palindrome")
else:
    print(f"{num} is not a palindrome")'''
    
#Using two pointer for str
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

# Example
num_str = "mom"
print(is_palindrome(num_str))  # True
    
  