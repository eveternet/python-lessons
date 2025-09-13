# ===============================
# Section 4: Lists and Tuples
# ===============================

# List and Tuples are pretty much the same, except that Tuples cannot be modified after it is set

# To create a list, set it using square brackets around items with commands between them
listOfNumbers: list = [1, 2, 3, 4, 5]

# To create a tuple, set it using circle brackets around the items with commands between them
tupleOfNumbers: tuple[int, ...] = (1, 2, 3, 4, 5)

# You can also change them to and from each other using the tuple and list function:
convertedTupleOfNumbers: tuple[int, ...] = tuple(listOfNumbers)
convertedListOfNumbers: list = list(tupleOfNumbers)

# ===============================
# Order and Indexing
# ===============================

# Lists and Tuples are ordered, which mens they have a defined order, which can be indexed.
# To view the value of a specific index, we use the square brackets with 0 being the first item
# This returns the value in the same data type as we put it in
print("Index 0 of listOfNumbers")
print(listOfNumbers[0]) # Prints 1

# Sometimes, you may not know how long a list is, and to view the last item, you can use negative indexes (-1 is the very last item)
print("\nIndex -1 of tupleOfNumbers:")
print(tupleOfNumbers[-1]) # Prints 5

# You can also slice a list, to say the starting and ending index, when using the square bracket notation
# To do this, you include a second value in the square bracket after a colon, with the ending index PLUS ONE
# This returns a new list of those values
print("\nIndex 0 to 2 of listOfNumbers")
print(listOfNumbers[0:3]) # Prints [1, 2, 3]

# You can slice a list "to the start / end" by not putting a value at the start / end. It looks like this
print("\nBeginning to index 2 of listOfNumbers")
print(listOfNumbers[:3]) # Prints [1, 2, 3]

print("\nIndex 2 to the end of listOfNumbers")
print(listOfNumbers[2:]) # Prints [3, 4, 5]

# Slicing can also work negative to positive, however the slicing is weird. Try experimenting yourself with it!

# You can also control how many "steps" you take per result with a 3rd value in the slice.
# The default value is 1, which means every value is added to the slice
# The value of 2 would mean every other value is added to the slice, starting from the first one you intended
print("\nSlicing listOfNumbers from index 1 to 4 with a step of 2")
print(listOfNumbers[1:5:2]) # Prints [2, 4]
# 3 and 5 are skipped, because they are "stepped over"

# ===============================
# Duplicates
# ===============================

# Lists and Tuples are able to have duplicate values:
aListWithDuplicates: list = [1, 1, 1, 1, 1, 1, 1] # This is valid

# ===============================
# Modification
# ===============================

# As mentioned earlier, tuples cannot be modified, but lists can.
# You can TECHNICALLY modify tuples by converting it into a list, but it is not recommended
# This part talks about how to modify lists

# Changing specific items:
# You can change what an item in a list is like this:
aListWithDuplicates[0] = 2 # This sets the first item to 2
print(aListWithDuplicates[0]) # Prints 2

# You can change a section using slicing, which lets you replace multiple values at once
sliceChangeList: list = [1, 2, 3, 4, 5]
sliceChangeList[1:3] = [20, 30, 40]
print("\nSliceChangeList with items replaced using slice assignment")
print(sliceChangeList) # Prints [1, 20, 30, 40, 5]

# Adding items:
# You can add items to a list using the append method:
listOfNumbers.append(7) # Since listOfNumbers used to have 5 items, this is the 6th item (index 5)
print("\nListOfNumbers with 7 added")
print(listOfNumbers) # Prints [1, 2, 3, 4, 5, 7]

# You can also use the insert method to insert it at a specific index:
listOfNumbers.insert(5, 6) # First number is the index, second number is the value
print("\nListOfNumbers with 6 added")
print(listOfNumbers) # Prints [1, 2, 3, 4, 5, 6, 7]

# You can also use insert with negative indexes, but keep in mind that you cannot reference them with the same index:
listOfNumbers.insert(-1, 6.5)
print("\nListOfNumbers index -1 with 6.5 added:")
print(listOfNumbers[-1]) # Prints 7
# This is because the insert occurs BEFORE the selected index - so in the spot BEFORE -1, which would be -2

# You can also add multiple items at once using the extend method:
extendList: list = [1, 2, 3]
extendList.extend([4, 5, 6])
print("\nExtendList with multiple items added using extend")
print(extendList) # Prints [1, 2, 3, 4, 5, 6]

# Removing items:
# You can remove items from lists in 2 ways - by removing the VALUE or removing the INDEX

# Using the remove() method, you can remove the first occurrence of a value
listOfNumbers.remove(6) # Removes the value 6 from the list of numbers
print("\nListOfNumbers after removing 6:")
print(listOfNumbers) # Prints [1, 2, 3, 4, 5, 6.5, 7]

aListWithDuplicates.remove(1) # This removes the FIRST value of 1, which is index 1.
print("\naListWithDuplicates after removing the first 1")
print(aListWithDuplicates) # Prints [2, 1, 1, 1, 1, 1]

# Using the pop() method, you can remove a specific index value
listOfNumbers.pop(5) # Removes the value at the 5th index, which is 6.5
print("\nListOfNumbers after removing the value at index 5")
print(listOfNumbers) # Prints [1, 2, 3, 4, 5, 7]
# Note: this moves all the indexes forward by 1, so index 5 is now 7

# If you do not specify an index to pop, it will remove the last value
listOfNumbers.pop() # Removes the last value, which is 7
print("\nListOfNumbers after removing the last value")
print(listOfNumbers) # Prints [1, 2, 3, 4, 5]

# You can also use del to remove an item by its index or even a range with slicing
delList: list = [10, 20, 30, 40, 50]
del delList[1] # Deletes the value at index 1
print("\nDelList after deleting index 1")
print(delList) # Prints [10, 30, 40, 50]
del delList[1:3] # Deletes a slice of values
print("DelList after deleting a slice from index 1 to 2")
print(delList) # Prints [10, 50]

# Sorting the list:
# You can sort lists alphanumerically (ascending)
messyToCleanList: list = [1, 6, 3, 6, 3, 1, 6, 34, 34, 2]
messyToCleanList.sort()
print("\nSorted messyToCleanList in ascending order")
print(messyToCleanList) # Prints [1, 1, 2, 3, 3, 6, 6, 6, 34, 34]

# You can reverse the order (descending) using the reverse = True argument in the method
messyToCleanList.sort(reverse=True)
print("\nSorted messyToCleanList in descending order")
print(messyToCleanList) # Prints [34, 34, 6, 6, 6, 3, 3, 2, 1, 1]

# You can also just reverse the list completely, without sorting, using the reverse method
reverseList: list = [1, 2, 3, 4, 5]
reverseList.reverse()
print("\nReverseList reversed in place with reverse()")
print(reverseList) # Prints [5, 4, 3, 2, 1]

# The list be of the similar type (strings and integers cannot be in the same list)
# EXCEPT
# If you use the key argument, which converts it all to the specified type, for example
mixedList: list = ["bananan", 4, False, "cat"]
mixedList.sort(key=str) # This means everything will be converted to string BEFORE it is sorted
print("\nSorted mixedList with key of str")
print(mixedList) # Prints [4, False, 'bananan', 'cat']

# ===============================
# Mini Challenge
# ===============================
# Create a list of your 5 favourite foods
# Add another food you like into it
# Remove the 2nd item in your list
# Sort the list in accending order
# Print the 2nd and 4th result in a list
