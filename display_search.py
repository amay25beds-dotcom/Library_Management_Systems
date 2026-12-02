from library_data import load_books


# Function 1: Display All Books
def display_books():

    books = load_books()

    if not books:
        print("No books available!")
        return

    print("\n======= BOOK DETAILS =======")

    for book in books:

        print("Book ID :", book["id"])
        print("Title   :", book["title"])
        print("Author  :", book["author"])
        print("Status  :", book["status"])
        print("---------------------------")


# Function 2: Search Book
def search_book():

    books = load_books()

    if not books:
        print("No books available!")
        return

    key = input("Enter Book ID or Title: ").strip().lower()

    if not key:
        print("Please enter a Book ID or Title!")
        return

    found = False

    for book in books:

        if (key == book["id"].lower()
                or key in book["title"].lower()):

            print("\nBook Found!")
            print("Book ID :", book["id"])
            print("Title   :", book["title"])
            print("Author  :", book["author"])
            print("Status  :", book["status"])

            found = True

    if not found:
        print("Book Not Found!")