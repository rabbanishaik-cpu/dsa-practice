
# Program to check if two strings are anagrams

# Get input from user
str1=input("Enter string 1")
str2=input("Enter string 2")

# Remove spaces and convert to lowercase for both strings
str1=str1.replace(" ","").lower()
str2=str2.replace(" ","").lower()

# Compare sorted characters of both strings
if sorted(str1)==sorted(str2):
    print("t")  # Print "t" if strings are anagrams
else:
    print("False")  # Print "False" if strings are not anagrams
