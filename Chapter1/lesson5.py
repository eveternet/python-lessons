# ===============================
# Section 5: Strings
# ===============================

# Strings are a list of characters, in a string
# They are declaring using quotes:
testString: str = "Hello World!"

# You can use both single and doublequotes
secondTestString: str = 'Hello World!'

# To use these quotes, make sure the outer quotes are different
thirdTestString: str = "Hello 'World'!"

# To have multiline strings, use 3 quotes (double or single)
# Multiline strings keep the location of the line breaks!
multiLineString: str = """
This is a multiline string woooooo
"""

# Tip: Even though comments are only single-line in python, you can use multiline strings as comments!
"""
Like this!
"""
# You even saw me use it in lesson 1's challenge!

# ===============================
# Modification
# ===============================

# Strings are actually just lists in disguse, so every list method works with them!
print("Number of 'l' in testString:")
print(testString.count("l")) # Prints 3, since there are 3 "l"s

# Yes, this includes slicing!
print("\nCharacter 1 to 5 in multilineString:")
print(multiLineString[0:5]) # Prints "This "

# There are some string specific things though, like setting everything to lower, upper or title case

# To set everything to uppercase, use the .upper() method
print("\ntestString in uppercase:")
print(testString.upper()) # Prints "HELLO WORLD!"

# To set everything to lowercase, use the .lower() method
print("\ntestString in lowercase:")
print(testString.lower()) # Prints "hello world!"

# To set everything to title case, use the .title() method
print("\ntestString in title case:")
print(testString.title()) # Prints "Hello World!"

# You can replace a specific character with another using the .replace() method
newTextString: str = testString.replace("World", "Cats")
print("\ntestString in with world replaced to cats ")
print(newTextString) # Prints "Hello Cats!"

# When you combine strings together, they do not automatically add a space
print("\ntestString + secondTestString:")
print(testString + secondTestString) # Prints "Hello World!Hello World!"

# To do that, you need to manually add a space string " "
print("\ntestString + ' ' + secondTestString:")
print(testString + " " + secondTestString) # Prints "Hello World! Hello World!"

# Alternatively, use a comma for concentation
print("\ntestString , secondTestString:")
print(testString , secondTestString) # Prints "Hello World! Hello World!"

# ===============================
# Formatting Strings
# ===============================

# You may have noticed that in every example, we label what we are about to print in a different print statement
# But what if we wanted to print it all in 1 line?
# There are multiple ways of doing this, including what we did with the + or the , to add 2 strings together
# For example
print("\ntestString: " + testString)

# Or
print("\nsecondTestString:", secondTestString)

# But we need to convert the variable to a string, to combine them. This is annoying, and inefficient
# So we can use what is called f-string to format the strings using variable
aRandomInteger: int = 10
print(f"\nThis is a random integer: {aRandomInteger}")

# The f before the quotes lets python know that when we use curly braces in this string, we are substituting it with a bit of code
# This can be anything from math, to additional formatting, to a variable!
print(f"\nThis is a random integer but to 2 decimal places: {aRandomInteger:.2f}")

print(f"\nThis is a random number I just divided (to 2 decimals): {(20 / 823):.2f}")

# You also may have noticed I add a "\n" before most of the print statements
# You may also have noticed that some of the prints have newlines before them and others do not
# I am using what is called "Escape Characters", a few characters to make special behaviour in python
# These are
print("\nNew\nLine")
print("\n\'Single Quote\'")
print("\n\"Double \" Quote")
print("\nBackslash\\")
print("\na\bBackspace")

# Less used ones
print("\nForm\fFeed") # Messes with a space
print("\n\x42") # Prints the value given the hex value
print("\n\101") # Prints a character depending the octal value provided
# VERY RARELY USED, DO NOT WORRY ABOUT IT

# ===============================
# Mini Challenge
# ===============================
# 1. Create a string of whatever you like
# 2. Concatenate a newline (\n) and add an f-string showing
#    a multiplication rounded to 2 decimals
# 3. Print the result with a label of "My lovely string: "
