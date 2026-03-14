# Week 2 Project - Student Grade Calculator.
## Project Overview
  A program where inputs Name and Marks from the User and shows the marks, Grade, and a Message.
  # Grading Logic :
     A: 90-100, B: 80-89, C: 70-79, D: 60-69, F: 0-59
  Used A Function.. printMsg(). which is made to avoid repeative lines of printing marks, grade, and a message.

---

## What I learned. 
  1. User can enter a non numeric value in the marks input so i added try-except to validate it.
  2. Use of function, to avoid repetative code os lines.
  3. use of while loop and if-else statements.

---

## Setup Instructions
1. Download and install Python from python.org/downloads
2. Make sure to check "Add Python to PATH" during installation
3. Download the file: grade_calculator.py
4. Open terminal/command prompt in the file's folder
5. Run the program by typing: python personal_intro.py

---

## Code Structure
```
week2-project/
│
├── grade_calculator.py   # Main program file
├── README.md             # Project documentation
├── test_cases.txt        # All the Grades tests entered here
└── screenshot/           # Program outputs screenshot folder
```

---

## Technical Details
- Language: Python 3
- Concepts used: variables, input(), print(), user defined function, while loop, if-else statement, Exception Handling
- No external libraries required 
- Grade is calculated in if-else statements, and a function is called to print the output.[Marks, Grade, Message]

---

## Screenshots
[📸 View Screenshots](screenshots/)

---

## Test evidence
```
Student Grade Calculator. 
Enter Student Name: Leo Master 
Enter student marks (0-100)98
📊 RESULT OF Leo Master: 
Marks: 98/100
Grade: A
THE BEST!!. Keep it up!!

Enter Student Name: Ajith    
Enter student marks (0-100): 71
📊 RESULT OF Ajith: 
MArks: 71/100
Grade: C
Nice!!. Keep it up!!

```