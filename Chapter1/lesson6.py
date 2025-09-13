# ===============================
# Section 6: Booleans and Logic
# ===============================

# Booleans just means a true or false value
from sys import call_tracing


boolVar: bool = True
altBoolVar: bool = False

# You can achieve using comparator to compare 2 sides of values:
print(f"Is 10 = 10? {10 == 10}") # True
print(f"Is 10 > 10? {10 > 10}") # False

# The full list of comparators include
# == (equals to)
# > (greater than)
# < (less than)
# <=(less than or equals to)
# >=(greater than or equals to)
# != (not equals to)

# Combinations of operators can be using the "and" and "or" keywords
print(f"Is 10 = 10 and 11 = 11? {10 == 10 and 11 == 11}") # True
print(f"Is 10 = 10 or 11 > 11? {10 == 10 or 11 > 11}") # True
print(f"Is 10 > 10 or 11 > 11? {10 > 10 or 11 > 11}") # False

# Most data types can be converted to boolean, and is usually true except:
# If a number is 0
# If the string is empty
# If the dictonary, tuple, set, list is empty
# If the boolean is false

# ===============================
# Logic
# ===============================

# You can use the if statement to utilise booleans
if True: # This is automatically True
    print("The if statement passed!")

if False:
    print("The if statement did not pass!")

if boolVar == True: # This is true
    print("MEOW!")

if boolVar != altBoolVar: # This is true
    print("WOOF!")

# There is also "else" to only execute if the if the statement is false
# And "elif" to check the conditional if the if statement is false

if False:
    print("This wont happen")
elif 10 == 10:
    print("This will happen")

if False:
    print("This wont happen too")
else:
    print("This will happen!")

# ===============================
# Match Case (Python 3.10+)
# ===============================

# In the case of having many scenarios, you may wish for an easier way than
animal: str = "cat"
if animal == "dog":
    print("Dog")
elif animal == "fish":
   print("Fish")
elif animal == "cat":
    print("Cat")
else:
    print("Other animal")

# You can use the match case method!
match animal:
    case "dog":
        print("Dog")
    case "fish":
        print("fish")
    case "cat":
        print("cat")
    case _:
        print("Other")


# ===============================
# Mini Challenge
# ===============================
# Print out whether each of these statements are True or False:
# 1. 25 is greater than 20 and less than 30
# 2. "hello" is equal to "Hello"
# 3. 42 is not equal to 0
# 4. 10 is greater than 20 or 5 is less than 10
# 5. not (15 > 3 and 2 < 1)
