from datetime import date
import re
from typing import Dict, List, Optional
import utils as ut

class Book:
    """
    Represents a book with its metadata and content.

    Attributes:
        title (str): The title of the book.
        author (str): The author of the book.
        release_date (date): The release date of the book.
        latest_update (date): The date of the latest update.
        language (str): The language the book is written in.
        content (str): The textual content of the book.
    """
    def __init__(self, title, author, release_date, latest_update, language, content) -> None:
        self.title: str = title
        self.author: str = author
        self.release_date: date = release_date
        self.latest_update: date = latest_update
        self.language: str = language
        self.content: str = content

    def get_title(self) -> str:
        """
        Get the title of the book.

        Returns:
            str: The title of the book.
        """
        return self.title

    def get_author(self) -> str:
        """
        Get the author of the book.

        Returns:
            str: The author of the book.
        """
        return self.author

    def get_release_date(self) -> date:
        """
        Get the release date of the book.

        Returns:
            date: The release date of the book.
        """
        return self.release_date

    def get_latest_update(self) -> date:
        """
        Get the latest update date of the book.

        Returns:
            date: The latest update date of the book.
        """
        return self.latest_update

    def get_language(self) -> str:
        """
        Get the language of the book.

        Returns:
            str: The language of the book.
        """
        return self.language

    def get_content(self) -> str:
        """
        Get the content of the book.

        Returns:
            str: The content of the book.
        """
        return self.content

    def count_words(self) -> int:
        """
        Count the number of words in a book content

        Returns:
            int: The number of words found.
        """
        return len(self.content.split())

    def count_lines(self) -> int:
        """
        Count the number of lines in a book content

        Returns:
            int: The number of lines found.
        """
        return len(self.content.splitlines())

    def count_spaces(self) -> int:
        """
        Count the number of spaces in a book content

        Returns:
            int: The number of spaces found.
        """
        return self.content.count(' ')

    def count_characters(self) -> int:
        """
        Count the number of characters in a book content

        Returns:
            int: The number of characters found.
        """
        return len(self.content)

    def count_pattern(self, pattern: str) -> int:
        """
        Count the occurrences of a specific pattern in a book content

        Args:
            pattern (str): The pattern to search for.

        Returns:
            int: The number of occurrences found.
        """
        match = re.findall(pattern, self.content)
        if match:
            return len(match)

        return 0


class Library:
    """
    Represents a collection of books.

    Attributes:
        books (list): A list of Book instances.
    """

    def __init__(self) -> None:
        self.books: Dict[str, Book] = {}

    def add_book(self, book: Book) -> bool:
        """
        Add a book to the library if not already present.
        Returns True if created, False if duplicate.

        Args:
            book (Book): The book instance to add.
        """
        # use the title as key (lowercase, no spaces)
        key = ut.clean_string(book.title)
        # remove empty keys
        if not key:
            return False
        # check/remove for duplicates
        if key in self.books:
            return False
        self.books[key] = book
        return True

    def get_book(self, key: str) -> Optional[Book]:
        """
        Retrieve a book by its title (key).

        Args:
            key (str): The key representing the title of the book to retrieve.

        Returns:
            Optional[Book]: The Book instance if found, else None.
        """
        key = key.strip().lower().replace(' ', '_').replace(':', '').replace(',', '').replace('\'', '')
        return self.books.get(key)

    def get_all_books(self) -> List[Book]:
        """
        Get a list of all books in the library.

        Returns:
            List[Book]: A list of all Book instances.
        """
        return list(self.books.values())


    def total_books(self) -> int:
        """
        Get the total number of books in the library.

        Returns:
            int: The total number of books.
        """
        return len(self.books)

    def total_words(self) -> int:
        """
        Get the total number of words across all books in the library.

        Returns:
            int: The total number of words.
        """
        return sum(book.count_words() for book in self.books.values())

    def total_lines(self) -> int:
        """
        Get the total number of lines across all books in the library.

        Returns:
            int: The total number of lines.
        """
        return sum(book.count_lines() for book in self.books.values())

    def total_characters(self) -> int:
        """
        Get the total number of characters across all books in the library.

        Returns:
            int: The total number of characters.
        """
        return sum(book.count_characters() for book in self.books.values())

    def total_spaces(self) -> int:
        """
        Get the total number of spaces across all books in the library.

        Returns:
            int: The total number of spaces.
        """
        return sum(book.count_spaces() for book in self.books.values())

    def total_pattern(self, pattern: str) -> int:
        """
        Get the total occurrences of a specific pattern across all books in the library.

        Args:
            pattern (str): The pattern to search for.

        Returns:
            int: The total number of occurrences found.
        """
        return sum(book.count_pattern(pattern) for book in self.books.values())