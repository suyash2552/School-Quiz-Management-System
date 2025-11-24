# --- DATA STORAGE ---

users = {
    # ADMIN
    "admin": {"name": "Principal", "password": "admin", "role": "admin", "high_score": 0},
    
    # TEACHERS
    "t1":    {"name": "Mr. Sharma", "password": "123", "role": "teacher", "high_score": 0},
    "t2":    {"name": "Mrs. Verma", "password": "456", "role": "teacher", "high_score": 0},
    
    # STUDENTS
    "s1":    {"name": "Rahul", "password": "123", "role": "student", "high_score": 0},
    "s2":    {"name": "Anita", "password": "abc", "role": "student", "high_score": 0},
    "s3":    {"name": "Vijay", "password": "123", "role": "student", "high_score": 0},
    "s4":    {"name": "Priya", "password": "pass", "role": "student", "high_score": 0},
    "s5":    {"name": "Amit",  "password": "123", "role": "student", "high_score": 0}
}

quiz_data = [
    {
        "question": "What is 5 + 5?",
        "options": ["A) 55", "B) 10", "C) 25", "D) 0"],
        "answer": "B"
    },
    {
        "question": "Which is a vowel?",
        "options": ["A) Z", "B) K", "C) E", "D) P"],
        "answer": "C"
    },
    {
        "question": "What is the capital of India?",
        "options": ["A) Mumbai", "B) Chennai", "C) Kolkata", "D) New Delhi"],
        "answer": "D"
    },
    {
        "question": "Which animal is the King of the Jungle?",
        "options": ["A) Lion", "B) Tiger", "C) Elephant", "D) Bear"],
        "answer": "A"
    },
    {
        "question": "How many days are in a Leap Year?",
        "options": ["A) 365", "B) 366", "C) 360", "D) 364"],
        "answer": "B"
    },
    {
        "question": "What is the chemical symbol for Water?",
        "options": ["A) O2", "B) CO2", "C) H2O", "D) NaCl"],
        "answer": "C"
    },
    {
        "question": "Which extension is used for Python files?",
        "options": ["A) .py", "B) .java", "C) .txt", "D) .html"],
        "answer": "A"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"],
        "answer": "B"
    },
    {
        "question": "What is the opposite of 'Cold'?",
        "options": ["A) Freeze", "B) Hot", "C) Ice", "D) Winter"],
        "answer": "B"
    },
    {
        "question": "Which is the National Bird of India?",
        "options": ["A) Parrot", "B) Eagle", "C) Peacock", "D) Swan"],
        "answer": "C"
    }
]

# --- FUNCTIONS ---

def admin_menu():
    while True:
        print("\n--- 🛡️ ADMIN PANEL ---")
        print("1. Add New Teacher")
        print("2. Add New Student")
        print("3. View All Users")
        print("4. Logout")
        
        choice = input("Select Option: ")
        
        if choice == "1" or choice == "2":
            new_id = input("Create User ID: ")
            
            if new_id in users:
                print("❌ ID already exists! Try another.")
                continue
                
            name = input("Enter Name: ")
            pwd = input("Create Password: ")
            
            if choice == "1":
                role = "teacher"
            else:
                role = "student"
            
            users[new_id] = {
                "name": name, 
                "password": pwd, 
                "role": role, 
                "high_score": 0
            }
            print(f"✅ New {role} added successfully!")

        elif choice == "3":
            print("\n--- 👥 REGISTERED USERS ---")
            print("ID  |  Name  |  Role")
            print("-" * 25)
            for uid in users:
                details = users[uid]
                print(f"{uid}  |  {details['name']}  |  {details['role']}")

        elif choice == "4":
            break
        else:
            print("❌ Invalid option")

def teacher_menu(teacher_name):
    while True:
        print(f"\n--- 👨‍🏫 TEACHER PANEL ({teacher_name}) ---")
        print("1. Add Question")
        print("2. View Questions")
        print("3. Delete Question") 
        print("4. Logout")
        
        choice = input("Select Option: ")
        
        if choice == "1":
            q_text = input("\nEnter Question: ")
            op_a = input("Option A: ")
            op_b = input("Option B: ")
            op_c = input("Option C: ")
            op_d = input("Option D: ")
            ans = input("Correct Answer (A/B/C/D): ").upper()
            
            new_q = {
                "question": q_text, 
                "options": [f"A) {op_a}", f"B) {op_b}", f"C) {op_c}", f"D) {op_d}"],
                "answer": ans
            }
            quiz_data.append(new_q)
            print("✅ Question Added!")
            
        elif choice == "2":
            print("\n--- 📝 QUIZ QUESTIONS ---")
            if len(quiz_data) == 0:
                print("⚠️ No questions available.")
            else:
                count = 1
                for q in quiz_data:
                    print(f"{count}. {q['question']} (Ans: {q['answer']})")
                    count = count + 1
                
        elif choice == "3":
            print("\n--- 🗑️ DELETE QUESTION ---")
            count = 1
            for q in quiz_data:
                print(f"{count}. {q['question']}")
                count = count + 1
            
            if len(quiz_data) == 0:
                print("Nothing to delete.")
                continue

            num_input = input("Enter question number to delete: ")
            
            if num_input.isdigit():
                index = int(num_input) - 1
                
                if index >= 0 and index < len(quiz_data):
                    removed = quiz_data.pop(index)
                    print(f"🗑️   Deleted: {removed['question']}")
                else:
                    print("❌ Invalid number. Check the list again.")
            else:
                print("❌ Error: Please enter a number only.")

        elif choice == "4":
            break

def student_menu(user_id):
    student_name = users[user_id]["name"]
    best_score = users[user_id]["high_score"]
    
    print(f"\n--- 🎓 STUDENT QUIZ ({student_name}) ---")
    print(f"🏆 Your Current High Score: {best_score}")
    
    if len(quiz_data) == 0:
        print("⚠️ No questions available.")
        return

    score = 0
    mistakes_list = []

    for q in quiz_data:
        print("\n❓ " + q["question"])
        for option in q["options"]:
            print(option)
            
        ans = input("Your Answer: ").upper()
        
        if ans == q["answer"]:
            print("✅ Correct")
            score = score + 1
        else:
            print("❌ Wrong")
            mistake = {"q": q["question"], "a": q["answer"]}
            mistakes_list.append(mistake)
    
    # Calculate percentage
    total_questions = len(quiz_data)
    percentage = (score * 100) / total_questions
    
    print("-" * 20)
    print(f"📊 Result: {score}/{total_questions}")
    print(f"📈 Percentage: {percentage}%")
    
    # Assign grade based on percentage
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"
    
    print(f"📜 Grade: {grade}")
    
    # Check if new high score
    if score > best_score:
        print(f"🎉 NEW HIGH SCORE! Old score was {best_score}.")
        users[user_id]["high_score"] = score
    else:
        print(f"💪 Keep trying! Your best is still {best_score}.")

    # Show mistakes
    if len(mistakes_list) > 0:
        print("\n--- 📝 REVIEW WRONG ANSWERS ---")
        count = 1
        for item in mistakes_list:
            print(f"{count}. {item['q']}")
            print(f"   👉 Correct Answer: {item['a']}")
            count = count + 1
    else:
        print("\n🌟 Perfect Score!")

def main():
    while True:
        print("\n=== 🏫 SCHOOL QUIZ MANAGEMENT SYSTEM ===")
        user_id = input("👤 Enter User ID: ")
        
        if user_id in users:
            password = input("🔑 Enter Password: ")
            
            if password == users[user_id]["password"]:
                
                user_role = users[user_id]["role"]
                user_name = users[user_id]["name"]
                
                print(f"✅ Login Successful! Welcome {user_name}.")
                
                if user_role == "admin":
                    admin_menu()
                elif user_role == "teacher":
                    teacher_menu(user_name)
                elif user_role == "student":
                    student_menu(user_id)
            else:
                print("❌ Wrong Password!")
        else:
            print("❌ User ID not found.")
            
        again = input("\nPress Enter to Login again or type 'exit' to close: ")
        if again == "exit":
            break

main()