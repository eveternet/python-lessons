# ===============================
# Section 7: Dictionaries
# ===============================

# Dictionary is used to store data in key value (kv) pairs
# This is most similar to JSON, one of the main modes of transporting information in the internet
# For example
thisdict: dict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

# You cannot have duplicate keys, but you can have duplicate values

# ===============================
# Reading values
# ===============================

# To read the value of a dictionary, you can either print the full dictonary, or index it via the key
print(f"Brand of the car: {thisdict['brand']}")

# You can read via .get() method
print(f"Model of the car: {thisdict['model']}")

# You can the keys of a dictionary using the keys() method
print(f"Keys in thisdict: {thisdict.keys()}")

# You can the values of a dictionary using the values() method
print(f"Values in thisdict: {thisdict.values()}")

# You can all the items in the dictionary in the format of tuples in a list using the items() method
print(f"Items in thisdict: {thisdict.items()}")

# You can check if a key is in a dictionary using the "in" keyword
if "brand" in thisdict:
    print("thisdict does have the key \"brand\"!!!")

# ===============================
# Changing values
# ===============================

# You can add values using the indexing method, like in lists
thisdict["year"] = 1965 # Updated
print(f"The cars year: {thisdict['year']}")

# You can also use the update() method
thisdict.update({"year": 1964}) # The format is dictionary inside the brackets
print(f"The cars year: {thisdict['year']}")

# You can add values by defining a new index and assigning a value to it
thisdict["color"] = "red" # Created
print(f"The cars colour: {thisdict['color']}")

# You can also add a value using update() method

# You can remove an item using the pop() method
thisdict.pop("color") # Removed
print(f"I removed color from {thisdict} :c")

# You can remove the last added item using popitem() method
thisdict.popitem()
print(f"I removed year from {thisdict} :c")

# You can clear the dictionary using the clear() method
thisdict.clear()
print(f"This is empty now: {thisdict}")

# You can also remove the dictionary using del
del thisdict
# print(thisdict) # This would error, as thisdict doesnt exist anymore

# You can copy dictionaries using the copy() method, like in lists
thisdict: dict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
} # redefining what we deleted

newThisDict: dict = thisdict.copy()

# ===============================
# Nested Dictionaries
# ===============================

# Yes, the value of a dictionary can be a dictionary

sillyDict: dict = {
    "value1": {
        1: 1
    },
    "value2": {
        2: 2
    }
}

# ===============================
# Mini Challenge
# ===============================
# 1. Create a dictionary called myPet with the following keys and values:
#    "type": "dog"
#    "name": "Fluffy"
#    "age": 5
#
# 2. Add a new key "color" with any color you like.
# 3. Change the value of "age" to 6.
# 4. Remove the "color" key from the dictionary.
# 5. Print out the value of "name".
