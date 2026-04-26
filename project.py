books = []
issued_books = []
def add_book():
    book = input("Enter the name of the book: ")
    books.append(book)
    print(f"Book '{book}' added successfully!")

def view_books():
    if len(books) == 0:
        print("No books available in the library.")
    else:
        print("Books available in the library:")
        for b in books:
            print(b)
            
def issue_book():
    book = input("Enter the name of the book to issue: ")
    if book in books:
        books.remove(book)
        issued_books.append(book)
        print(f"Book '{book}' issued successfully!")
    else:
        print(f"Book '{book}' is not available in the library.")

def return_book():
    book = input("Enter the name of the book to return: ")
    if book in issued_books:
        issued_books.remove(book)
        books.append(book)
        print(f"Book '{book}' returned successfully!")
    else:
        print(f"Book '{book}' was not issued from the library.")

def library():
    while True:
        print("Menu")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")
        
        choice = int(input("Enter your choice: ")) 
        if choice == 1:
            add_book()
        elif choice == 2:
            view_books()
        elif choice == 3:
            issue_book()
        elif choice == 4:
            return_book()
        elif choice == 5:
            print("Exiting the library system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


library()