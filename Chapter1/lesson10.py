# ===============================
# Section 10: Importing & Modules
# ===============================

# Modules are files containing Python code that can be imported into other files
# This allows us to reuse functions and variables from other Python files
# We can import functions from lesson 9 to demonstrate this

# ===============================
# Basic Import
# ===============================

# The most basic way to import is to use the "import" keyword followed by the module name
import lesson9

# Now we can use the functions from lesson9 using dot notation
lesson9.printMeow()  # This will print "Meow"

# Let's use the number list generator function
myNumbers: list = lesson9.numberListGenerator()
print(f"First 10 numbers: {myNumbers[:10]}")

# And let's use the name hello function
lesson9.nameHelloSayer("Python Student")

# ===============================
# Specific Function Import
# ===============================

# Instead of importing the whole module, we can import specific functions
from lesson9 import additionCalculator, loopingthroughalistfunction

# Now we can use these functions directly without the module name
result: int | float = additionCalculator(15, 25)
print(f"15 + 25 = {result}")

# Let's use the looping function with a small range
print("Numbers from 1 to 5:")
loopingthroughalistfunction(range(1, 6))

# ===============================
# Import with Aliases
# ===============================

# We can give imported functions or modules different names using "as"
from lesson9 import nameHelloSayer as sayHello

# Now we use the function with its new name
sayHello("Alice")
sayHello("Bob")

# We can also alias the whole module
import lesson9 as l9

# Use functions from the aliased module
numbers: list = l9.numberListGenerator()
print(f"Last 5 numbers: {numbers[-5:]}")

# ===============================
# Import All (Not Recommended)
# ===============================

# You can import everything from a module using *
# However, this is generally not recommended as it can cause naming conflicts
# from lesson9 import *

# ===============================
# Built-in Modules
# ===============================

# Python comes with many built-in modules that provide additional functionality
import math
import random
import datetime

# Using the math module
print(f"Pi is approximately: {math.pi}")
print(f"Square root of 16: {math.sqrt(16)}")
print(f"2 to the power of 3: {math.pow(2, 3)}")

# Using the random module
print(f"Random number between 1 and 100: {random.randint(1, 100)}")
randomColors: list = ["red", "blue", "green", "yellow", "purple"]
print(f"Random color: {random.choice(randomColors)}")

# Using the datetime module
currentTime = datetime.datetime.now()
print(f"Current date and time: {currentTime}")

# ===============================
# Creating Our Own Functions to Export
# ===============================

# Let's create some functions that could be imported by other files
def greetUser(name: str, language: str = "en") -> None:
    """Greets a user in different languages"""
    greetings: dict = {
        "en": f"Hello, {name}!",
        "es": f"¡Hola, {name}!",
        "fr": f"Bonjour, {name}!",
        "de": f"Hallo, {name}!",
        "ja": f"こんにちは, {name}!"
    }
    if language in greetings:
        print(greetings[language])
    else:
        print(f"Hello, {name}! (Language not supported)")

def calculateCircleArea(radius: float) -> float:
    """Calculates the area of a circle given its radius"""
    return math.pi * (radius ** 2)

def generatePasswordSuggestion(length: int = 8) -> str:
    """Generates a simple password suggestion"""
    characters: str = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    password: str = ""
    for _ in range(length):
        password += random.choice(characters)
    return password

# Let's test our new functions
greetUser("Maria", "es")
greetUser("Jean", "fr")
greetUser("Unknown Person", "xyz")  # This will use English as fallback

circleArea: float = calculateCircleArea(5.0)
print(f"Area of a circle with radius 5: {circleArea:.2f}")

passwordSuggestion: str = generatePasswordSuggestion(12)
print(f"Password suggestion: {passwordSuggestion}")

# ===============================
# Combining Imported and Local Functions
# ===============================

# Let's create a function that uses both imported and local functions
def demonstrateCalculations() -> None:
    """Demonstrates using functions from lesson9 and local functions"""
    print("=== Calculation Demonstration ===")
    
    # Using lesson9 functions
    sum_result: int | float = additionCalculator(10, 20)
    print(f"Addition from lesson9: 10 + 20 = {sum_result}")
    
    # Using local function with imported math
    area: float = calculateCircleArea(3.0)
    print(f"Circle area calculation: radius 3 = {area:.2f}")
    
    # Using random numbers with lesson9 function
    num1: int = random.randint(1, 100)
    num2: int = random.randint(1, 100)
    random_sum: int | float = additionCalculator(num1, num2)
    print(f"Random calculation: {num1} + {num2} = {random_sum}")

# Run our demonstration
demonstrateCalculations()

# ===============================
# Mini Challenge
# ===============================
# 1. Import the math module and use it to:
#    - Calculate the square root of 144
#    - Find the ceiling of 7.3 using math.ceil()
#    - Calculate 5 factorial using math.factorial()
#
# 2. Create a function called "weatherReport" that:
#    - Takes a temperature in Celsius as input
#    - Uses random.choice() to pick a random weather condition
#    - Prints a formatted weather report
#    - Example: "Today is 25°C and sunny"
#
# 3. Use the greetUser function created above to greet yourself in 3 different languages
