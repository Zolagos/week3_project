def add_blocker():
    """Allows the user to write a 'Daily Blocker' to the file."""
    blocker = input("What is your daily blocker? ")
    # We use 'a' (append) mode to avoid deleting the previous work
    with open("database.txt", "a") as file:
        file.write(blocker + "\n")
    print("Blocker saved successfully.")

def fetch_blockers():
    """Read the data using try/except to handle errors."""
    try:
        # We tried to open and read the file
        with open("database.txt", "r") as file:
            print("\n--- Current Daily Blockers ---")
            for line in file:
                print(f"- {line.strip()}")
    except FileNotFoundError:
        # If the file does not exist, Python catches the error here.
        print("Warning: The file 'database.txt' does not exist yet.")

def main():
    # Menú sencillo para interactuar
    print("1. Add Blocker\n2. Fetch Blockers")
    choice = input("Select an option: ")
    
    if choice == "1":
        add_blocker()
    elif choice == "2":
        fetch_blockers()
    else:
        print("Invalid option.")

if __name__ == "__main__":
    main()

"""
ENGLISH PRACTICE

Protocol Selection:
I would use Slack to report a file error because it allows for immediate 
communication with the team. This channel is effective for resolving 
technical issues quickly without cluttering email inboxes. I will ensure 
the message is clear and includes the specific error message found.

Vocabulary Integration:
This script ensures data persistence by saving user input into a text file. 
When the user wants to see the logs, the script will fetch the information 
from the database. I implemented logic to prevent the user from accidental 
overwrite of data, and I will reach out to my lead if any bugs persist.
"""
