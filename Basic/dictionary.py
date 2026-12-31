my_dict = {

    "name" : "sohag",
    "age" : 22,
    "city" : "cumilla"
}

print(my_dict) # {'name': 'sohag', 'age': 22, 'city': 'cumilla'}

arr = my_dict.keys()

print(arr)

person = { "name" : "alice" , "age" : 26 , "city" : "new york"}

# Using the dict() constructor
person1 = dict( name = "bob" , age = 29 , city = "london")

# Creating an empty dictionary
empty_dic = {}

print(person["name"])
print( person.get("age"))

#Modifying Dictionary:

person["age"] = 24
person["country"] = "USA"
print(person)

# Removing Items:

del person["city"]
age = person.pop("age")

print(person)

#Dictionary Methods:
print(person.keys())  # Get all keys
print(person.values())  # Get all values
print(person.items())  # Get key-value pairs
print(len(person))

#Looping Through a Dictionary:

for key , valu in person.items():
    print(key , ":" , valu)


hash = { 'a' : 1 , 'b' : 2}

for i in hash:
    print(str(i) + " = " + str(hash[i]))



