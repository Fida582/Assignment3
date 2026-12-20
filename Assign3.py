# Assignment 3: Check Unique Characters in a String
# Problem Statement: Write a function has_unique_chars(s) that checks whether a given string contains all unique characters.

# Do not use Python’s built-in set data structure. Allowed characters: All ASCII characters (a-z, A-Z, 0-9, symbols). 
# Example: Input: s = python Output: True

def has_unique_chars(s):
    unique_char=[]
    for char in s:    
        if char in unique_char: 
            return False
        else:
              unique_char.append(char)  
    return True
    
s=input("Enter a string:")
print(has_unique_chars(s))

