import os
import json
from models import Book, Library

def load_books() -> None:
    """
    Load all books from the 'books' folder and save them to a JSON file.
    """
    books = []
    books_folder = "books"

    # Check if books folder exists
    if not os.path.exists(books_folder):
        print(f"Error: '{books_folder}' folder not found!")
        return

    # Process each .txt file in the books folder
    for filename in os.listdir(books_folder):
        if filename.endswith('.txt'):
            filepath = os.path.join(books_folder, filename)

            try:
                # Read the entire file content
                with open(filepath, 'r', encoding='utf-8') as file:
                    content = file.read()

                # Extract book information
                book_data = {
                    "title": extract_info(content, "Title:"),
                    "author": extract_info(content, "Author:"),
                    "release_date": extract_info(content, "Release date:"),
                    "latest_update": extract_info(content, "Most recently updated:"),
                    "language": extract_info(content, "Language:"),
                    "content": content
                }

                books.append(book_data)
                print(f"Loaded: {book_data['title'] or filename}")

            except Exception as e:
                print(f"Error reading {filename}: {e}")

    # Save to JSON file
    try:
        with open('books.json', 'w', encoding='utf-8') as json_file:
            json.dump(books, json_file, indent=2, ensure_ascii=False)

        print(f"\nSuccessfully saved {len(books)} books to 'books.json'")

    except Exception as e:
        print(f"Error saving to JSON: {e}")

def extract_info(content, label):
    """
    Extract information from content based on a label.
    """
    lines = content.split('\n')

    for line in lines:
        if line.strip().startswith(label):
            # Get everything after the label
            info = line.replace(label, '').strip()
            if info:
                return info

    return None


def build_library() -> Library:
    """
    Retrieve  the list of books from the JSON file and return a library instance.
    """
    try:
        with open('books.json', 'r', encoding='utf-8') as json_file:
            books = json.load(json_file)

        if not books:
            print("No books found in 'books.json'.")
            return Library()

        library = Library()
        for book_data in books:
            book = Book(
                title           = book_data.get('title', 'Unknown Title'),
                author          = book_data.get('author', 'Unknown Author'),
                release_date    = book_data.get('release_date', 'Unknown Release Date'),
                latest_update   = book_data.get('latest_update', 'Unknown Update Date'),
                language        = book_data.get('language', 'Unknown Language'),
                content         = book_data.get('content', '')
            )
            library.add_book(book)

        return library

    except FileNotFoundError:
        print("Error: 'books.json' file not found. Please make sure there are .txt books inside the books/ folder.")
        return Library()
    except json.JSONDecodeError:
        print("Error: 'books.json' is not a valid JSON file.")
        return Library()
    except Exception as e:
        print(f"An error occurred: {e}")
        return Library()