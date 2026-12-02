import json

FILE_NAME = "books.json"


def issue_book():
    book_id = input("Enter Book ID to issue: ").strip()

    if not book_id:
        print("Please enter a Book ID.")
        return

    with open(FILE_NAME, "r") as file:
        books = json.load(file)

    for book in books:
        if str(book["id"]) == book_id:
            if book["copies"] > 0:
                book["copies"] -= 1
                with open(FILE_NAME, "w") as file:
                    json.dump(books, file, indent=4)
                print("Book issued successfully!")
            else:
                print("Book is not available.")
            return

    print("Book not found.")


def return_book():
    book_id = input("Enter Book ID to return: ").strip()

    if not book_id:
        print("Please enter a Book ID.")
        return

    with open(FILE_NAME, "r") as file:
        books = json.load(file)

    for book in books:
        if str(book["id"]) == book_id:
            book["copies"] += 1
            with open(FILE_NAME, "w") as file:
                json.dump(books, file, indent=4)
            print("Book returned successfully!")
            return

    print("Book not found.")