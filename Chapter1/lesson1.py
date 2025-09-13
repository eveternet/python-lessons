# ===============================
# Section 1: Really basic stuff
# ===============================

## This is a variable:
x = 5

print("\nPrinting x:")
print(x)  # Prints 5 in the console

# Most variables can be reassigned for example
x = 3
print("\nPrinting updated x:")
print(x) # This now prints 3

# =============================================
# Variable Types and How to Read (Basic Level)
# =============================================

# From this point onward, you may notice a colon and type after the variable name
# This is called a type suggestion (or type hint).
# Python won’t enforce it, but it’s good practice, makes code easier to read,
# and in other languages it’s required.

### Text variables
strVar: str = "This is called a string"
print("\nPrinting strVar:")
print(strVar)  # Prints "This is called a string"

### Number variables
intVar: int = 30  # This is called an integer
print("\nPrinting intVar:")
print(intVar)  # Prints 30

fltVar: float = 0.5  # This is called a float (numbers with decimals)
print("\nPrinting fltVar:")
print(fltVar)  # Prints 0.5

complexVar: complex = 3 + 4j
# This is called a complex number (j means i which is sqrt(-1), so imaginary numbers)
print("\nPrinting complexVar:")
print(complexVar)  # Prints 3+4j

### Bool types
boolVar: bool = True  # This is called a boolean (True / False)
print("\nPrinting boolVar:")
print(boolVar)  # Prints True


# ===============================
# Sequence Types
# ===============================

listVar: list = [3, 4]
# A "list" of other variables (in other languages this is called an array)
print("\nPrinting listVar:")
print(listVar)  # Prints [3, 4]

print("\nPrinting listVar[0]:")
print(listVar[0])  # Prints 3

print("\nPrinting listVar[1]:")
print(listVar[1])  # Prints 4

print("\nPrinting listVar[-1]:")
print(listVar[-1])  # Prints 4

print("\nPrinting listVar[-2]:")
print(listVar[-2])  # Prints 3

tupleVar: tuple = (3, 4, 5)
# Like a list, but you cannot modify it
print("\nPrinting tupleVar:")
print(tupleVar)  # Prints (3, 4, 5)

rangeVar: range = range(0, 6, 1)
# Gives you an efficient list-like type for number ranges
# The exact range is start → stop-1, with steps of the third number
print("\nPrinting rangeVar:")
print(rangeVar)  # Prints range(0, 6)

print("\nPrinting list(rangeVar):")
print(list(rangeVar))  # Prints [0, 1, 2, 3, 4, 5]

setVar: set = {"setitem1", "setitem2", "setitem3"}
# Made to do set theory calculations in math (learn it in school lol)
print("\nPrinting setVar:")
print(setVar)  # Order may vary

frozSetVar: frozenset = frozenset({"setitem1", "setitem2", "setitem3"})
# Same as a set, but unmodifiable (frozen in place)
print("\nPrinting frozSetVar:")
print(frozSetVar)  # Prints frozenset({'setitem1', 'setitem2', 'setitem3'})


# ===============================
# Mapping Type (key value pairs)
# ===============================
dictVar: dict = {
    "key": "value",
    "key2": "value2",
    "key3": "value3",
    "key4": "value4",
}
# This is a dictionary, where each key points to a value
# Useful for storing structured data (e.g., info about a person)

print('\nPrinting dictVar["key"]:')
print(dictVar["key"])  # Prints "value"

print('\nPrinting dictVar["key2"]:')
print(dictVar["key2"])  # Prints "value2"

print("\nPrinting dictVar.keys():")
print(dictVar.keys())  # Prints all keys

print("\nPrinting dictVar.values():")
print(dictVar.values())  # Prints all values


# ===============================
# Binary Types
# ===============================
byteArrayVar: bytearray = bytearray(b"Hello")
# Stores "Hello" in raw bytes (modifiable, like a list)
byteVar: bytes = b"Hello"
# bytearray but frozen (immutable)
mvVar: memoryview = memoryview(byteArrayVar)
# Lets you view/edit the raw memory without copying

print('\nPrinting mvVar[0]:')
print(mvVar[0])  # Prints 72 (the byte value for 'H')


# ===============================
# None
# ===============================
noneVar: None = None  # Represents “nothing”
print("\nPrinting noneVar:")
print(noneVar)  # Prints None


# ===============================
# Mini Challenge
# ===============================
# Make a name, age and height variable, and set them to your name, age and height
# Output this below:
"""
My name is:
[Your name]
My age is:
[Your age]
My height is:
[Your height]
"""
