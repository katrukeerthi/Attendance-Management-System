from datetime import datetime

# Mark Attendance
def mark_attendance():
    name = input("Enter Your Name: ").strip()

    if name == "":
        print("Please enter a valid name.")
        return

    try:
        with open("attendance.txt", "r") as file:
            data = file.readlines()
    except FileNotFoundError:
        data = []

    names = [line.strip().split(" - ")[-1] for line in data]

    if name in names:
        print("Student already marked present.")
    else:
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("attendance.txt", "a") as file:
            file.write(f"{current_time} - {name}\n")

        print("Attendance Marked Successfully.")


# View Attendance
def view_attendance():
    try:
        with open("attendance.txt", "r") as file:
            data = file.readlines()

        if len(data) == 0:
            print("No attendance records found.")
            return

        print("\n" + "-" * 60)
        print(f"{'S.No':<6}{'Name':<20}{'Date & Time'}")
        print("-" * 60)

        count = 0

        for i, line in enumerate(data, start=1):
            parts = line.strip().split(" - ")

            if len(parts) == 2:
                date_time = parts[0]
                name = parts[1]

                print(f"{i:<6}{name:<20}{date_time}")
                count += 1

        print("-" * 60)
        print("Total Students:", count)

    except FileNotFoundError:
        print("No attendance records found.")


# Clear Attendance
def clear_attendance():
    confirm = input("Are you sure? (Y/N): ")

    if confirm.upper() == "Y":
        open("attendance.txt", "w").close()
        print("Attendance Cleared Successfully.")
    else:
        print("Operation Cancelled.")


# Main Menu
while True:
    print("\n===== ATTENDANCE MANAGEMENT SYSTEM =====")
    print("1. Mark Attendance")
    print("2. View Attendance")
    print("3. Clear Attendance")
    print("4. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        mark_attendance()

    elif choice == "2":
        view_attendance()

    elif choice == "3":
        clear_attendance()

    else:
        print("Invalid Choice. Please try again.")
    print("THANK YOU")
