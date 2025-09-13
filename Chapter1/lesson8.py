# ===============================
# Section 8: Loops
# ===============================

# Loops allow you to execute the same amount of code repeatedly
# This is useful so you do not have to write a lot of code
# Or if you do not know how many times you need to execute 1 line of code
# You can do this in 2 ways:
# for loops and while loops

# ===============================
# For Loops
# ===============================
# For loops are for sequencial loops
# They require an iterable items: List, Tuples, Range, Dictonaries, String, Sets and Frozensets
# The syntax works like this
# for i in {iterable}:
#   code
# so for example:
for i in "astring":
    print(f"Letter {i}") # Prints each letter out
print() # Linebreak

for i in [1, 2, 3, 4, 5]:
    print(f"Number {i}") # Prints each number out
print()

for i in (1, 2, 3, 4, 5):
    print(f"Number {i}") # Prints each number out again
print()

# The rest should make intuitive sense (except for sets, as I have not taught that yet)
# Except dictionaries, which will only print the key
dictionaryexample: dict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
for i in dictionaryexample:
    print(f"The key of this is {i}")
    print(f"The value of it can be read as {dictionaryexample[i]}\n") # Since i is the key, you can read the value this way

# Alternatively, you can use the .values() method
for i in dictionaryexample.values():
    print(f"The value of this is {i}\n")

# ===============================
# While Loops
# ===============================
# The basic idea of a while loop is to keep looping while a condition remains True
# For example:
listExample = [1, 2, 3]
while len(listExample) < 5: # So while there is less than 5 items in the dictionary example from earlier
    print("Hi - This will print twice")
    listExample.append(4) # This will append 4 twice, since after the first time, it will loop again
print()

# ===============================
# Break; Continue
# ===============================
# break and continue are 2 very important keywords in loops
# break ends the loop no matter what
# this can help prevent infinite loops like in the below examples
while True: # This loops forever
    print("Loop :3\n")
    break # This stops the loop after the first time

aList: list = [1, 2, 3, 4, 5]
for i in aList:
    print(i)
    aList.append(i+5) # This makes the list infinite
    if i == 100:
        print() # Newline for formatting
        break # this makes the loop break after a while

# continue ends this iteration and moves on to the next interation
aList: list = [1, 2, 3, 4, 5]
for i in aList:
    if i == 1:
        continue
    print(i) # 1 wont be printed because it has moved onto the next loop

# ===============================
# Mini Challenge
# ===============================
# Copy the below line into your own project file again:
alistofnumbers: list = list(range(100)) + list(range(50))
# Print a list of numbers in from that list that satisfies these requirements:
# They are a even number
# They are a not a power of 3
# Then print a second list of numbers from the rejected numbers list that:
# Are not even
# Are a power of 3
