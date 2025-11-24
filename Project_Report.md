# SCHOOL QUIZ MANAGEMENT SYSTEM - Project Report


**Project Title:** School Quiz Management System  

**Course:** Python Essentials

**Submitted By:** Suyash Sinha

**Reg No:** 25BCE11052

**College:** VIT Bhopal University 

**Guided By:** Dr. Sasmita Padhy & Dr. Lakshmi D

---

## INTRODUCTION

I developed a **School Quiz Management System** using basic Python. It's a command-line application for schools to manage quizzes and track student performance.

The system has three user types:
- **Admin:** Adds teachers/students and views all users
- **Teachers:** Add, view, and delete quiz questions  
- **Students:** Take quizzes, see results with percentage/grades, and review mistakes

I have used Python dictionaries and lists for data storage

---

## PROBLEM STATEMENT

Schools needed a simple quiz management system. I identified these problems:
1. Manual quiz creation and grading was time-consuming
2. No automatic score calculation
3. No storage of student performance data
4. Students couldn't get instant feedback
5. No access control between teachers and students

I solved these using basic Python with role-based authentication.

---

## FUNCTIONAL REQUIREMENTS

**Admin Features:**
- Login with authentication
- Add teachers and students
- View all registered users

**Teacher Features:**
- Login with authentication
- Add questions with 4 options (A/B/C/D)
- View all questions
- Delete questions

**Student Features:**
- Login with authentication
- Take quizzes
- Get immediate feedback (correct/wrong)
- See score, percentage, and letter grade
- Review wrong answers with correct solutions
- Track personal high score

---

## NON-FUNCTIONAL REQUIREMENTS

1. **Usability:** Simple numbered menus, clear instructions
2. **Reliability:** Input validation prevents crashes
3. **Performance:** Instant responses (in-memory storage)
4. **Security:** Password-protected login, role-based access
5. **Simplicity:** Uses only basic Python concepts

---

## SYSTEM ARCHITECTURE

My system follows a simple menu-driven architecture:
![alt text](/Flowcharts/system_architecture.png)


**Data Flow:**
- `users` dictionary stores all user information (id, name, password, role, scores)
- `quiz_data` list stores all questions with options and correct answers
- When a user logs in, I check their credentials against the users dictionary
- Based on their role, I show different menus
- When a student takes quiz, I compare their answers to quiz_data and calculate results

---

## DESIGN DIAGRAMS

### A) Use Case Diagram

The system has 3 main actors and their use cases:
![alt text](/Flowcharts/use_case_diagram.png)


### B) Workflow Diagram (Student Taking Quiz)
![alt text](/Flowcharts/workflow_diagram.png)


### C) Sequence Diagram (Teacher Adding Question)
![alt text](/Flowcharts/sequence_diagram.png)


### D) Component Diagram
![alt text](/Flowcharts/component_diagram.png)

---

## DESIGN DECISIONS & RATIONALE

**Dictionary for Users:** Fast lookup with `if user_id in users`, easy to add new users

**List for Questions:** Maintains order, easy iteration with `for q in quiz_data`

**Role-Based Menus:** Security (students can't modify answers), better user experience

**Immediate Grading:** Students get instant feedback using formula `(score × 100) / total`

---

## IMPLEMENTATION DETAILS

**Key Functions:**

1. `main()`: Handles login and routes users by role
2. `admin_menu()`: Adds users, displays user list
3. `teacher_menu()`: Manages questions (add/view/delete)
4. `student_menu()`: Runs quiz, calculates scores, shows results

**Grading Logic:**
```
Percentage >= 90  → Grade A+
Percentage >= 80  → Grade A
Percentage >= 70  → Grade B
Percentage >= 60  → Grade C
Percentage >= 50  → Grade D
Percentage < 50   → Grade F
```

**Data Structures:**
```python
users = {"s1": {"name": "Rahul", "password": "123", 
                "role": "student", "high_score": 0}}

quiz_data = [{"question": "...", "options": [...], 
              "answer": "B"}]
```

---

## SCREENSHOTS / RESULTS

### Login Screen
![alt text](/Screenshots/login_screen.png)

### Student Quiz Result
![alt text](/Screenshots/student_quiz_result.png)

### Teacher Menu
![alt text](/Screenshots/teacher_menu.png)

### Admin Menu
![alt text](/Screenshots/admin_menu.png)

---

## TESTING APPROACH

**Test Cases Conducted:**

1. **Invalid Login** - Wrong ID/password → Shows error ✅
2. **Admin Add Student** - New student can login ✅
3. **Teacher Add Question** - Question appears in quiz ✅
4. **Score Calculation** - 7/10 = 70%, Grade B ✅
5. **High Score Tracking** - Keeps highest score ✅
6. **Delete Question** - List updates correctly ✅
7. **Review Mistakes** - Shows all wrong answers ✅
8. **Input Validation** - Invalid menu choice handled ✅

---

## CHALLENGES FACED

1. **No Data Persistence:** Data disappears when program closes. I accepted this since I haven't learned file handling yet.

2. **Password Security:** Stored passwords as plain text (learning limitation).

3. **Tracking Mistakes:** Created `mistakes_list` to store wrong answers for review at the end.

4. **Duplicate IDs:** Added check `if new_id in users` to prevent duplicates.

5. **Grading Logic:** Designed a fair grading scale using if-elif chain.

---

## LEARNINGS & KEY TAKEAWAYS

**Python Concepts I Learned:**
- Dictionaries vs Lists (key-based vs ordered)
- Loops (for and while) for iteration and menus
- Conditionals (if-elif-else chains) for grading
- Input validation (isdigit(), membership checking)
- String formatting with f-strings

**Design Principles I Applied:**
- Role-based access control for security
- Function separation (one task per function)
- Data organization (grouping related information)
- User experience (clear menus, immediate feedback)

---

## FUTURE ENHANCEMENTS

1. **File Persistence** - Save data to files (requires file handling)
2. **Leaderboard** - Show top 5 students by score
3. **Question Categories** - Organize by subject (Math, Science, GK)
4. **Randomize Questions** - Different order each attempt
5. **Edit Questions** - Teachers can modify existing questions
6. **Timer** - Add time limit for quizzes
7. **Password Encryption** - Secure password storage
8. **Statistics Dashboard** - Show class performance metrics
9. **Difficulty Levels** - Mark questions as Easy/Medium/Hard
10. **Multiple Attempts Tracking** - Count how many times student took quiz

---

## REFERENCES

1. **Vityarthi's Python Essential Course** - https://vityarthi.com/course/python-essentials-2

2. **Python Official Documentation** - https://docs.python.org/3/  
   (Dictionaries, lists, and built-in functions)

3. **GeeksforGeeks** - Quiz application concepts and control flow

---

## CONCLUSION

I successfully created a School Quiz Management System using basic Python concepts. The project demonstrates my understanding of dictionaries, lists, functions, loops, and conditionals to solve a real-world problem. The system is functional, user-friendly, and scalable for future enhancements when I learn file handling and databases.
