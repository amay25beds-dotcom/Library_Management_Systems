import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("books.json")

def load_books():

    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        print("Error reading database!")
        return []

def save_books(books):

    with open(DATA_FILE, "w") as file:
        json.dump(books, file, indent=4)