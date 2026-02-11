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



