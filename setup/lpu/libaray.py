STUDENTS_FILE = "students.txt"
BOOKS_FILE = "books.txt"
ISSUED_FILE = "issued.txt"


# ---------------- Load Functions ---------------- #

def load_students():
    students = {}
    try:
        with open(STUDENTS_FILE, "r") as f:
            for line in f:
                reg, pwd = line.strip().split(",")
                students[reg] = pwd
    except FileNotFoundError:
        open(STUDENTS_FILE, "w").close()
    return students


def load_books():
    books = {}
    try:
        with open(BOOKS_FILE, "r") as f:
            for line in f:
                book, qty = line.strip().split(",")
                books[book] = int(qty)
    except FileNotFoundError:
        open(BOOKS_FILE, "w").close()
    return books


def save_books(books):
    with open(BOOKS_FILE, "w") as f:
        for book, qty in books.items():
            f.write(f"{book},{qty}\n")


def load_issued():
    issued = {}
    try:
        with open(ISSUED_FILE, "r") as f:
            for line in f:
                reg, book = line.strip().split(",")
                issued[reg] = book
    except FileNotFoundError:
        open(ISSUED_FILE, "w").close()
    return issued


def save_issued(issued):
    with open(ISSUED_FILE, "w") as f:
        for reg, book in issued.items():
            f.write(f"{reg},{book}\n")


# ---------------- Authentication ---------------- #

def register():
    students = load_students()
    reg = input("Enter Registration ID: ")

    if reg in students:
        print("❌ Registration ID already exists")
        return

    pwd = input("Set Password: ")
    with open(STUDENTS_FILE, "a") as f:
        f.write(f"{reg},{pwd}\n")

    print("✅ Registration successful")


def login():
    students = load_students()
    reg = input("Registration ID: ")
    pwd = input("Password: ")

    if reg in students and students[reg] == pwd:
        print("✅ Login successful")
        student_menu(reg)
    else:
        print("❌ Invalid login")


# ---------------- Library Functions ---------------- #

def view_books():
    books = load_books()
    print("\nAvailable Books:")
    for book, qty in books.items():
        print(f"{book} - {qty}")


def issue_book(reg):
    books = load_books()
    issued = load_issued()

    if reg in issued:
        print("❌ You already issued a book")
        return

    view_books()
    book = input("Enter book name to issue: ")

    if book in books and books[book] > 0:
        books[book] -= 1
        issued[reg] = book
        save_books(books)
        save_issued(issued)
        print("✅ Book issued successfully")
    else:
        print("❌ Book not available")


def return_book(reg):
    books = load_books()
    issued = load_issued()

    if reg not in issued:
        print("❌ No book to return")
        return

    book = issued[reg]
    books[book] += 1
    del issued[reg]

    save_books(books)
    save_issued(issued)
    print("✅ Book returned successfully")


# ---------------- Student Menu ---------------- #

def student_menu(reg):
    while True:
        print("\n--- Student Library Menu ---")
        print("1. View Books")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            view_books()
        elif choice == "2":
            issue_book(reg)
        elif choice == "3":
            return_book(reg)
        elif choice == "4":
            break
        else:
            print("❌ Invalid choice")


# ---------------- Main Menu ---------------- #

def main():
    while True:
        print("\n===== LPU Library Backend =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Goodbye 👋")
            break
        else:
            print("❌ Invalid choice")


main()
