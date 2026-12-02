from add_book import add_book
from display_search import display_books, search_book
from issue_return import issue_or_return_book

def main():

    while True:

        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. Display All Books")
        print("3. Search Book")
        print("4. Issue / Return Book")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == '1':
            add_book()

        elif choice == '2':
            display_books()

        elif choice == '3':
            search_book()

        elif choice == '4':
            issue_or_return_book()

        elif choice == '5':
            print("Thank you for using Library Management System!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()