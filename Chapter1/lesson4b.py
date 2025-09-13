# =======================================
# Section 4: Lists and Tuples (extended)
# =======================================

# =======================================
# Making a copy
# =======================================

# Tuples can be copied by making a new variable and setting it to the old tuple
tupleA: tuple = (1, 2, 3)
tupleB: tuple = tupleA
print("Tuple B:")
print(tupleB) # Prints: (1, 2, 3)

# While this works in lists, the result actually causes the 2 values to be linked
listA: list = [1, 2, 3]
listB: list = listA
listB.pop(1)
print("\nList A after popping List B index 1:")
print(listA) # Prints [1, 3] even though it itself isn't modified

# To circumvent this, we use the .copy() method lists have to make a brand new copy in the memory
listC: list = listA.copy()
listC.pop(1)
print("\nList A after popping List C index 1:")
print(listA) # Prints [1, 3], not [1] in listC
print("\nList C after popping List C index 1:")
print(listC) # Prints [1]

# This issue occurs because under the hood, the memory for each points to the same thing
# unless you specifcally do not want it to, using .copy()
# This issue does not occur in tuples since, you cannot modify tuples
# When a tuple is converted into a list, this issue is removed. So there is no harm there.

# =======================================
# Combining multiple tuples / lists
# =======================================

# You can combine two of each using a simple addition method
listD: list = listA + listC
print("\nList D:")
print(listD) # Prints: [1, 3, 1]
tupleC: tuple = tupleA + tupleB
print("\nTuple C:")
print(tupleC) # Prints: (1, 2, 3, 1, 2, 3)

# =======================================
# Counting number of items
# =======================================

# You can count the number of items using the len() function
print("\nLength of list D:")
print(len(listD)) # Prints 3

print("\nLength of tuple C:")
print(len(tupleC)) # Prints 6

# You can count the number of occurances in a list / tuple using the .count() method
print("\nOccurance of 1 in list D:")
print(listD.count(1)) # Prints 2

print("\nOccurance of 1 in tuple C:")
print(tupleC.count(1)) # Prints 2

# ===============================
# Mini Challenge
# ===============================
# Copy the next line into your project file:
alonglist: list = list(range(100)) + list(range(50))
# Print the following information out:
# How many items are in the list?
# How many times does 49 show up in the list?
