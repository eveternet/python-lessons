# Python Learning Challenge - Student Management System

## Overview
This challenge is designed for Python learners who have completed lessons 1-10. You'll build a complete student management system!

## What You'll Practice
- **Functions** - Creating reusable code blocks
- **Dictionaries** - Storing structured student data
- **Lists** - Managing collections of students
- **Loops** - Iterating through data and implementing sorting
- **Input/Output** - Getting user input and displaying results
- **Error Handling** - Making your program robust
- **Sorting Algorithms** - Understanding bubble sort and selection sort

## The Challenge
Create a menu-driven program that can:

1. **Display Students** - Show all students in a formatted table
2. **Add Students** - Use `input()` to gather student information
3. **Sort by Admin Number** - Implement bubble sort (descending)
4. **Sort by GPA** - Implement selection sort (ascending)
5. **Search Students** - Find a student by admin number
6. **Load Test Data** - Populate with sample students

Each student should have:
- Admin Number (string)
- Name (string)
- Email (string)
- Group Number (integer)
- GPA (float, 0.0-4.0)

## Files

### `lesson11.py`
The main challenge file with:
- Complete starter code
- All helper functions provided
- Detailed comments explaining each part
- Instructions embedded in the code

### `lesson11_solution.py`
Complete solution including bonus features:
- Input validation and error handling
- Duplicate prevention
- Delete and update functionality
- GPA statistics calculation
- Group filtering

## Getting Started

1. **Run the program**:
   ```bash
   python lesson11.py
   ```

2. **Test the features**:
   - Use option 9 to load sample data
   - Try sorting to see the algorithms in action
   - Add your own students with option 2

3. **Study the code**:
   - Read through each function
   - Understand how dictionaries store student data
   - See how lists manage multiple students
   - Watch the sorting algorithms work step by step

## Key Learning Points

### Data Structure
Students are stored as dictionaries in a list:
```python
students = [
    {"admin_no": "2101252Y", "name": "Alice", "email": "alice@mail.com", "group": 1, "gpa": 2.2},
    {"admin_no": "2121613Y", "name": "Bob", "email": "bob@mail.com", "group": 1, "gpa": 3.5}
]
```

### User Input with Validation
```python
while True:
    try:
        gpa = float(input("Enter GPA (0.0-4.0): "))
        if 0.0 <= gpa <= 4.0:
            break
        else:
            print("GPA must be between 0.0 and 4.0!")
    except ValueError:
        print("Please enter a valid number for GPA!")
```

### Sorting Algorithms
- **Bubble Sort**: Compares adjacent elements and swaps if needed
- **Selection Sort**: Finds minimum/maximum and places it in correct position
- Both show their progress pass by pass

## Bonus Challenges

Once you complete the basic version, try these extensions:

1. **Delete Students** - Remove students from the system
2. **Update Information** - Modify existing student details
3. **Prevent Duplicates** - Check for duplicate admin numbers
4. **Calculate Statistics** - Average GPA, highest/lowest scores
5. **Group Filtering** - Show students from specific groups
6. **Save to File** - Persist data between program runs

## Tips for Success

1. **Start Small** - Run the program first, then study the code
2. **Test Thoroughly** - Try edge cases like empty lists
3. **Read the Output** - Watch how sorting algorithms progress
4. **Experiment** - Modify the code to see what happens
5. **Ask Questions** - Use comments to understand each part

## Common Pitfalls

- **Index Errors**: Remember lists start at 0
- **Type Errors**: Convert input strings to numbers when needed
- **Empty Lists**: Check if students exist before sorting
- **Case Sensitivity**: Use `.lower()` for comparisons

## Next Steps

After mastering this challenge:
- Learn about file I/O to save data permanently
- Explore more advanced sorting algorithms
- Study object-oriented programming concepts
- Build more complex applications

## Getting Help

If you get stuck:
1. Read the error messages carefully
2. Check the solution file for reference
3. Review the relevant lesson files
4. Test small parts of your code individually

Remember: The goal is learning, not perfection! Take your time and understand each concept thoroughly.
