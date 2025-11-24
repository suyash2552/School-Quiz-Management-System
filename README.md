# School Quiz Management System

## Project Title
**School Quiz Management System** - A Python CLI Application.

## Overview
The software solution for this project is intended to digitize school assessments.  Students can take quizzes with immediate feedback, teachers can curate questions, and administrators can manage users.  It shows how to create a useful application using fundamental Python concepts like lists, dictionaries, loops, and functions.

## Features
* **Role-Based Access Control:** Separate menus for students, teachers, and administrators.
* **Question Management:** Teachers can Add and Delete questions dynamically.
* **Real-Time Scoring:** Instant calculation of results.
* **Grading System:** Auto-assigns grades (A+, B, C, etc.) based on percentage.
* **High Score System:** Tracks the user's best score in the current session.
* **Input Validation:** Prevents crashes when non-numeric input is entered for deletion.
* **Review System:** Displays a report of wrong answers at the end of the quiz.

## Technologies/Tools Used
* **Language:** Python
* **Interface:** Command Line Interface (CLI) / Terminal
* **IDE:** VS Code / IDLE / Pycharm

## 🔑 Default Login Credentials
Since this system uses an in-memory database, please use the following pre-configured accounts to log in and test the system.

### 1. Administrator
* **User ID:** `admin`
* **Password:** `admin`
* *Access:* Can add new Teachers and Students.

### 2. Teachers
| User ID | Password | Name |
| :--- | :--- | :--- |
| `t1` | `123` | Mr. Sharma |
| `t2` | `456` | Mrs. Verma |

### 3. Students
| User ID | Password | Name |
| :--- | :--- | :--- |
| `s1` | `123` | Rahul |
| `s2` | `abc` | Anita |
| `s3` | `123` | Vijay |
| `s4` | `pass` | Priya |
| `s5` | `123` | Amit |

## Steps to Install & Run
1.  **Prerequisite:** Ensure Python is installed on your computer.
2.  Download the `main.py` file.
3.  Open your terminal or command prompt.
4.  Navigate to the folder containing the file.
5.  Run the command:
    ```bash
    python main.py
    ```

## Instructions for Testing
To see the full capabilities of the system, try the following path:
1.  **Login as Admin (`admin`/`admin`):** Add a new student user. Logout.
2.  **Login as Teacher (`t1`/`123`):** Add a new question and delete Question #1. Logout.
3.  **Login as Student (`s1`/`123`):** Take the quiz. Intentionally answer one wrong to see the "Review Mistakes" feature. Check your Grade at the end.

## Screenshots
### Login Screen
![alt text](/Screenshots/login_screen.png)

### Student Quiz Result
![alt text](/Screenshots/student_quiz_result.png)

### Teacher Menu
![alt text](/Screenshots/teacher_menu.png)

### Admin Menu
![alt text](/Screenshots/admin_menu.png)
