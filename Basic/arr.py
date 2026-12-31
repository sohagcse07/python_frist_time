'''
numbers = [10, 20, 30, 40, 50]
fruits = ["Apple", "Banana", "Mango"]
mixed = [1, "Hello", 3.5, True]  # Different types allowed

print(numbers)  # [10, 20, 30, 40, 50]
print(fruits)   # ['Apple', 'Banana', 'Mango']
print(mixed)    # [1, 'Hello', 3.5, True]

arr = [10, 20, 30, 40, 50]

print(arr[0])   # First element (10)
print(arr[-1])  # Last element (50)
print(arr[2:4]) # [30, 40] (Slicing)


arr = [1, 2, 3]
arr.append(4)        # Add element at the end
arr.insert(1, 10)    # Insert 10 at index 1
arr.remove(2)        # Remove first occurrence of 2
arr.pop()            # Remove last element
arr.sort()           # Sort list in ascending order
arr.reverse()        # Reverse the list

print(arr)


arr = [10, 20, 30]
print(20 in arr)   # True
print(50 not in arr) # True
'''

l = [3,29,19 ,38]

b = [29,100]

l.extend(b)
b = sum(l)
l.sort()

print(l)
print(b)