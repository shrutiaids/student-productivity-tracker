import json
from datetime import date
import matplotlib.pyplot as plt
print("================================")
print("  STUDENT PRODUCTIVITY TRACKER")
print("================================")

print("Welcome to your productivity tracker!")

print("\n1. Add Task")
print("2. View Tasks")
print("3. Complete Task")
print("4. Delete Task")
print("5. Study Time Tracker")
print("6. Productivity Report")
print("7. Exit")


tasks = []

def add_task():

    task = input("Enter your task: ")

    tasks.append(task)

    print("Task added successfully!")
add_task()

print(tasks)


def view_tasks():

    if len(tasks) == 0:
        print("No tasks available!")

    else:
        print("\nYour Study Tasks:")

        for i, task in enumerate(tasks, start=1):
            print(i, ".", task)
add_task()
add_task()

view_tasks()


def complete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    task_number = int(input("Enter task number to complete: "))

    if 1 <= task_number <= len(tasks):

        print("Task completed:", tasks[task_number - 1])

    else:
        print("Invalid task number!")



def delete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    task_number = int(input("Enter task number to delete: "))

    if 1 <= task_number <= len(tasks):

        removed_task = tasks.pop(task_number - 1)

        print("Task deleted:", removed_task)

    else:
        print("Invalid task number!")

while True:

    print("\n===== STUDENT PRODUCTIVITY TRACKER =====")

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("Thank you for using the tracker!")
        break

    else:
        print("Invalid choice! Try again.")

def save_tasks():

    with open("tasks.json", "w") as file:

        json.dump({"tasks": tasks}, file, indent=4)

def load_tasks():

    try:

        with open("tasks.json", "r") as file:

            data = json.load(file)

            return data["tasks"]

    except FileNotFoundError:

        return []

def add_task():

    title = input("Enter your task: ")

    new_task = {
        "title": title,
        "completed": False
    }

    tasks.append(new_task)

    save_tasks()

    print("Task added and saved successfully!")

def view_tasks():

    if len(tasks) == 0:

        print("No tasks available!")

    else:

        print("\nYour Study Tasks:")

        for i, task in enumerate(tasks, start=1):

            if task["completed"]:
                status = "Completed"

            else:
                status = "Pending"

            print(i, ".", task["title"], "-", status)

def complete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    task_number = int(input("Enter task number: "))

    if 1 <= task_number <= len(tasks):

        tasks[task_number - 1]["completed"] = True

        save_tasks()

        print("Task marked as completed!")

    else:

        print("Invalid task number!")

def delete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    task_number = int(input("Enter task number to delete: "))

    if 1 <= task_number <= len(tasks):

        removed_task = tasks.pop(task_number - 1)

        save_tasks()

        print("Deleted:", removed_task["title"])

    else:

        print("Invalid task number!")

tasks = load_tasks()


while True:

    print("\n===== STUDENT PRODUCTIVITY TRACKER =====")

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("Thank you for using the tracker!")
        break

    else:
        print("Invalid choice!")


import json
from datetime import date


def save_study_sessions():

    with open("study_data.json", "w") as file:

        json.dump(
            {"study_sessions": study_sessions},
            file,
            indent=4
        )


def load_study_sessions():

    try:

        with open("study_data.json", "r") as file:

            data = json.load(file)

            return data["study_sessions"]

    except FileNotFoundError:

        return []


study_sessions = load_study_sessions()


def add_study_session():

    subject = input("Enter subject name: ")

    try:
        hours = float(input("Enter study hours: "))

        if hours <= 0:
            print("Study hours must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    session = {
        "subject": subject,
        "hours": hours,
        "date": str(date.today())
    }

    study_sessions.append(session)

    save_study_sessions()

    print("Study session saved successfully!")


add_study_session()


def view_study_sessions():

    if len(study_sessions) == 0:

        print("No study records available!")

    else:

        print("\n===== STUDY HISTORY =====")

        for i, session in enumerate(study_sessions, start=1):

            print("\nSession:", i)

            print("Subject:", session["subject"])

            print("Hours:", session["hours"])

            print("Date:", session["date"])


def total_study_time():

    today = str(date.today())

    total = 0

    for session in study_sessions:

        if session["date"] == today:

            total = total + session["hours"]

    print("\n===== TODAY'S PRODUCTIVITY =====")

    print("Date:", today)

    print("Total study hours:", total)




def task_statistics():

    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    pending_tasks = total_tasks - completed_tasks

    print("\n===== TASK STATISTICS =====")

    print("Total tasks:", total_tasks)

    print("Completed tasks:", completed_tasks)

    print("Pending tasks:", pending_tasks)


def task_completion_percentage():

    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    if total_tasks == 0:

        percentage = 0

    else:

        percentage = (completed_tasks / total_tasks) * 100

    print("\n===== TASK COMPLETION =====")

    print("Completion percentage:", round(percentage, 2), "%")


def study_statistics():

    total_hours = sum(
        session["hours"] for session in study_sessions
    )

    today = str(date.today())

    today_hours = sum(
        session["hours"]
        for session in study_sessions
        if session["date"] == today
    )

    print("\n===== STUDY STATISTICS =====")

    print("Total study hours:", round(total_hours, 2))

    print("Today's study hours:", round(today_hours, 2))


def subject_analysis():

    subject_hours = {}

    for session in study_sessions:

        subject = session["subject"]

        hours = session["hours"]

        if subject in subject_hours:

            subject_hours[subject] += hours

        else:

            subject_hours[subject] = hours

    print("\n===== SUBJECT-WISE ANALYSIS =====")

    if len(subject_hours) == 0:

        print("No study records available!")

    else:

        for subject, hours in subject_hours.items():

            print(subject, ":", hours, "hours")


def show_productivity_graph():

    subject_hours = {}

    for session in study_sessions:

        subject = session["subject"]

        hours = session["hours"]

        if subject in subject_hours:

            subject_hours[subject] += hours

        else:

            subject_hours[subject] = hours

    if len(subject_hours) == 0:

        print("No study data available to create graph!")

        return

    subjects = list(subject_hours.keys())

    hours = list(subject_hours.values())

    plt.figure(figsize=(8, 5))

    plt.bar(subjects, hours)

    plt.xlabel("Subjects")

    plt.ylabel("Study Hours")

    plt.title("Subject-wise Study Time")

    plt.tight_layout()

    plt.show()

def productivity_report():

    print("\n========== PRODUCTIVITY REPORT ==========")

    task_statistics()

    task_completion_percentage()

    study_statistics()

    subject_analysis()

    print("\n==========================================")

while True:

    print("\n===== STUDENT PRODUCTIVITY TRACKER =====")

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Add Study Session")
    print("6. View Study Sessions")
    print("7. Total Study Time")
    print("8. Productivity Report")
    print("9. View Productivity Graph")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        add_study_session()

    elif choice == "6":
        view_study_sessions()

    elif choice == "7":
        total_study_time()

    elif choice == "8":
        productivity_report()

    elif choice == "9":
        show_productivity_graph()

    elif choice == "10":
        print("Thank you for using the tracker!")
        break

    else:
        print("Invalid choice! Try again.")
        