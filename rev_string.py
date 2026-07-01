"""
ALGORITHM: String Reversal using Python Slice Notation
========================================================
Method: Slice with negative step ([::-1])

How it works:
1. Uses slice notation [start:stop:step]
2. Empty start/stop means begin and end of string
3. Step = -1 means iterate backwards by 1 character
4. Returns a new reversed string

Example: "rabs" → "sbar"
"""

def reverse_string(text):
    return text[::-1]

user_input=input("Enter a string: ")
print (reverse_string(user_input))

def reverse_string_char(ttext):
    charSplit=list(ttext)
    return charSplit[::-1]
print (reverse_string_char("rab"))

def palindrome(ptext):
    temp=reverse_string("anna")
    if ptext==temp:
        return True
    else: return False
print(palindrome("abb"))