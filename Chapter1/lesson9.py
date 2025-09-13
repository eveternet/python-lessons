# ===============================
# Section 9: Functions
# ===============================

# Functions are little chunks of code that runs every time a 1 line is called
# It can be made using the "def" keyword like this
# def functionName(input):
#   code
#   # optional: return output
# We will break this down step by step
def printMeow() -> None: # the -> None is the type suggestion for functions, it means the type of output is expected
    print("Meow")

# Every time this function is called from now on, the word meow will be typed
printMeow() # Meow gets printed
# And you can use it infinitely!
printMeow() # Meow gets printed
printMeow() # Meow gets printed
printMeow() # Meow gets printed

# But what if we need it to give me back a value, instead of printing a response
# That's what return is for!
def numberListGenerator() -> list: # In this case we will return a list
    numberlist: list = list(range(100))
    return numberlist

# So now we can use this function to get a list of numbers whenever we want
aNewList: list = numberListGenerator()
print(f"The 36th number in my list: {aNewList[35]}")

# We can also have inputs in our function
def nameHelloSayer(name: str) -> None:
    print(f"Hello {name}!")
nameHelloSayer("Evie")

# Putting it together
def additionCalculator(a: int | float, b: int | float) -> int | float: # The | operator means can be either type
    return a + b # Returns the sum of a and b
# To test
print(f"The sum of 5 and 7 is {additionCalculator(5, 7)}")

# Of course, we can use whatever we want in the functions that is taught earlier!
def loopingthroughalistfunction(input: list | tuple | range) -> None:
    for i in input:
        print(i)
loopingthroughalistfunction(range(100))

# ===============================
# Mini Challenge
# ===============================
# Just like the addition function earlier, make a function for each operation below:
# Addition, Subtraction, Multiplcation, Division, Exponents and Roots

# ===============================
# Mini Challenge 2
# ===============================
# Make 1 function called calculator
# Make it take 3 inputs:
# Value 1
# Value 2
# and operation
# If the operation is a string for any of the 6 operators earlier, compute and return the math
# If the operation is not valid, return a string saying error
