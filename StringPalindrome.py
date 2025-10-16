def Str_palindrome(s, left, right):
    if left >= right:
        return True

    # If characters don't match → not palindrome
    if s[left] != s[right]:
        return False

    # Move inward
    return Str_palindrome(s, left + 1, right - 1)


# Example
s = "moaoms"
print(Str_palindrome(s, 0, len(s) - 1))
    
    

    