import os

def create_file():
    filename = input("Enter file name: ")
    with open(filename, "w") as f:
        data = input("Enter content: ")
        f.write(data)
    print("File created successfully.")

def insert_file():
    filename = input("Enter file name: ")
    if os.path.exists(filename):
        with open(filename, "r+") as f:
            data = input("Enter content to insert: ")
            old = f.read()
            f.seek(0, 0)
            f.write(data + "\n" + old)
        print("Data inserted at beginning.")
    else:
        print("File not found.")

def replace_file():
    filename = input("Enter file name: ")
    if os.path.exists(filename):
        old_text = input("Enter text to replace: ")
        new_text = input("Enter new text: ")
        with open(filename, "r") as f:
            content = f.read()
        content = content.replace(old_text, new_text)
        with open(filename, "w") as f:
            f.write(content)
        print("Text replaced successfully.")
    else:
        print("File not found.")

def append_file():
    filename = input("Enter file name: ")
    if os.path.exists(filename):
        with open(filename, "a") as f:
            data = input("Enter content to append: ")
            f.write("\n" + data)
        print("Data appended successfully.")
    else:
        print("File not found.")

def read_file():
    filename = input("Enter file name: ")
    if os.path.exists(filename):
        with open(filename, "r") as f:
            print("---- File Content ----")
            print(f.read())
    else:
        print("File not found.")

def rename_file():
    old = input("Enter old file name: ")
    new = input("Enter new file name: ")
    if os.path.exists(old):
        os.rename(old, new)
        print("File renamed successfully.")
    else:
        print("File not found.")

def delete_file():
    filename = input("Enter file name: ")
    if os.path.exists(filename):
        os.remove(filename)
        print("File deleted successfully.")
    else:
        print("File not found.")

def working_directory():
    print("Current Directory:", os.getcwd())

def change_directory():
    new_dir = input("Enter new directory path: ")
    try:
        os.chdir(new_dir)
        print("Directory changed successfully.")
    except FileNotFoundError:
        print("Invalid directory.")

# Main Menu
while True:
    print("\n==== File Handling Application ====")
    print("1. Create File")
    print("2. Insert at Beginning")
    print("3. Replace Text")
    print("4. Append Content")
    print("5. Read File")
    print("6. Rename File")
    print("7. Delete File")
    print("8. Show Working Directory")
    print("9. Change Directory")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_file()
    elif choice == "2":
        insert_file()
    elif choice == "3":
        replace_file()
    elif choice == "4":
        append_file()
    elif choice == "5":
        read_file()
    elif choice == "6":
        rename_file()
    elif choice == "7":
        delete_file()
    elif choice == "8":
        working_directory()
    elif choice == "9":
        change_directory()
    elif choice == "10":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid option. Please try again.")
