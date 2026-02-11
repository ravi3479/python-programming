library = {}

login_id=int(input("enter your registration number"))
password= 2525

def add_book():
    book_name = input("Enter book name: ").lower()
    quantity = int(input("Enter quantity: "))
    
    if book_name in library:
        library[book_name] += quantity
    else:
        library[book_name] = quantity
    
    print("Book added successfully!\n")


def display_books():
    if not library:
        print("Library is empty.\n")
    else:
        print("\nAvailable Books:")
        for book, qty in library.items():
            print(f"{book.title()} : {qty}")
        print()


def issue_book():
    book_name = input("Enter book name to issue: ").lower()
    
    if book_name in library and library[book_name] > 0:
        library[book_name] -= 1
        print("Book issued successfully!\n")
    else:
        print("Book not available.\n")


def return_book():
    book_name = input("Enter book name to return: ").lower()
    
    if book_name in library:
        library[book_name] += 1
    else:
        library[book_name] = 1
    
    print("Book returned successfully!\n")


while True:
    print("===== Library Management System =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        display_books()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        print("Thank you for using Library Management System.")
        break
    else:
        print("Invalid choice. Try again.\n")
