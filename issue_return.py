from library_data import load_books, save_books

def issue_or_return_book():
    books = load_books()
    book_id = input("Enter Book ID: ")

    for book in books:
        if book["id"].lower() == book_id.lower():

            print("\n1. Issue Book")
            print("2. Return Book")

            choice = input("Enter choice: ")

            if choice == '1':
                if book["status"] == "Issued":
                    print("Book already issued!")
                else:
                    book["status"] = "Issued"
                    save_books(books)
                    print("Book issued successfully!")

            elif choice == '2':
                if book["status"] == "Available":
                    print("Book is already available!")
                else:
                    book["status"] = "Available"
                    save_books(books)
                    print("Book returned successfully!")
            else:
                print("Invalid choice!")

            return

    print("Book ID not found!")