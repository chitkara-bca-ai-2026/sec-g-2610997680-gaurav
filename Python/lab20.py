import os

filename = os.path.join(os.path.dirname(__file__), "daily_log.txt")

if not os.path.exists(filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write("[01] 09:00 AM - System server startup verified.\n")
        file.write("[02] 10:30 AM - Morning attendance synchronized.\n")
        file.write("[03] 02:15 PM - Network security patch applied.\n")


def append_entry(filename, entry):
    with open(filename, "a", encoding="utf-8") as file:
        file.write(entry + "\n")
    print("New entry added to daily_log.txt.")


def display_log(filename):
    with open(filename, "r", encoding="utf-8") as file:
        entries = file.readlines()

    print("\nDAILY LOG BOOK")
    for entry in entries:
        print(entry.strip())
    print("Total logged entries:", len(entries))


while True:
    print("\n1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        entry = input("Enter log entry: ")
        append_entry(filename, entry)
    elif choice == "2":
        display_log(filename)
    elif choice == "3":
        print("Thank you for using the Daily Log Book. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")