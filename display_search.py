import json

FILE_NAME = "books.json"


# Display all books
def display_books():
    try:
        with open(FILE_NAME, "r") as file:
            books = json.load(file)

        if not books:
            print("No books available.")
            return

        print("\n--- Library Books ---")
        for book in books:
            print("Book ID:", book["id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Available Copies:", book["copies"])
            print("----------------------")

    except FileNotFoundError:
        print("Books file not found.")


# Search book by title
def search_book():
    title = input("Enter book title to search: ").strip()

    if not title:
        print("Please enter a book title.")
        return

    try:
        with open(FILE_NAME, "r") as file:
            books = json.load(file)

        found = False

        for book in books:
            if title.lower() in book["title"].lower():
                print("\nBook Found!")
                print("Book ID:", book["id"])
                print("Title:", book["title"])
                print("Author:", book["author"])
                print("Available Copies:", book["copies"])
                found = True

        if not found:
            print("Book not found.")

    except FileNotFoundError:
        print("Books file not found.")