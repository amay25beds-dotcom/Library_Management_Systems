from library_data import load_books, save_books

def add_book():

    books = load_books()

    book_id = input("Enter Book ID: ")

    for book in books:
        if book["id"].lower() == book_id.lower():
            print("Book ID already exists!")
            return

    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    new_book = {
        "id": book_id,
        "title": title,
        "author": author,
        "status": "Available"
    }

    books.append(new_book)

    save_books(books)

    print("Book added successfully!")