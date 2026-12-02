from library_data import load_books

def display_books():
    books = load_books()

    if not books:
        print("No books available!")
        return

    for book in books:
        print("\nBook ID:", book["id"])
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Status:", book["status"])

def search_book():
    books = load_books()
    key = input("Enter Book ID or Title: ").strip().lower()

    found = False

    for book in books:
        if (key == book["id"].lower()
                or key in book["title"].lower()):
            print("\nBook Found!")
            print("Book ID:", book["id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Status:", book["status"])
            found = True

    if not found:
        print("Book Not Found!")