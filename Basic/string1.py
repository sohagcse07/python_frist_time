
a = "hello im sohag"

print( a[6]) 

s = "Python"
print(s[0])  # First character (P)
print(s[-1]) # Last character (n)

print(len(s)) #String Length

s1 = "Programming"

print(s1[0:5]) # Output: 'Progr'  (Characters from index 0 to 4)
print(s1[:6])    # Output: 'Progra' (Start from 0 to index 5)
print(s1[4:])    # Output: 'ramming' (Start from index 4 to end)
print(s1[::-1])  # Output: 'gnimmargorP' (Reverse string)

s2 = "hello world"

print(s2.upper())
print(s2.lower())
print(s2.title())# Hello World
print(s2.capitalize())# Hello world
print(s2.count("l"))
print(s2.find("world"))  # 6 (Index where "world" starts)
print(s2.replace("world", "Sohag"))  # hello Sohag

ans = ''.join(sorted(s2)) 
sorted_s = ''.join(sorted(s2, key = str.lower))
print(sorted_s)
print(ans)

s3 = "Python123"

print(s3.isalpha())  # False (Contains numbers)
print(s3.isdigit())  # False (Contains letters)
print(s3.isalnum())  # True  (Contains only letters and numbers)
print(s3.isspace())  # False (Not only spaces)


