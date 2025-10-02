import storage
from models import Book, Library
import streamlit as st
import utils as ut
st.set_page_config(page_title="Book Browser", page_icon=":books:", layout="centered")



def display_books(library) -> None:
    """
    Display the list of books
    """
    st.header("Library")
    st.subheader(f"{library.total_books()} Books Available")

    if library.total_books() > 0:
        filtered_books = [{
            'title': book.get_title(),
            'author': book.get_author(),
            'Release date': book.get_release_date(),
            'Latest update': book.get_latest_update(),
            'Language': book.get_language(),
        } for book in library.get_all_books()]

        st.dataframe(filtered_books, width='stretch')
    else:
        st.info("No book available yet.")


def display_operations_per_books(library) -> None:
    """
    Display statistics for each book, including counts of spaces, words, characters and lines.

    Args:
        books (list): List of book dictionaries to process.
    """
    st.subheader("Books Statistics")

    if library.total_books() > 0:
        ops_books = [{
            'Title': book.get_title(),
            'Author': book.get_author(),
            'Spaces count': ut.format_number(book.count_spaces()),
            'Words count': ut.format_number(book.count_words()),
            'Lines count': ut.format_number(book.count_lines()),
            'Characters count': ut.format_number(book.count_characters())
        } for book in library.get_all_books()]
        totals = {
            '': 'Totals',
            'Spaces count': ut.format_number(library.total_spaces()),
            'Words count': ut.format_number(library.total_words()),
            'Lines count': ut.format_number(library.total_lines()),
            'Characters count': ut.format_number(library.total_characters())
        }

        st.dataframe(ops_books, width='stretch')
        st.dataframe([totals], width='stretch')
    else:
        st.info("No book available yet.")

def show_pattern_occurences(library) -> None:
    """
    Display the number of occurrences of a specific pattern in a specific book or in all of them.

    Args:
        books (list): List of book dictionaries to process.
    """
    st.subheader(":mag: Pattern Occurences")
    with st.form("search_pattern"):
        book_titles = []
        book_titles = ["All books"] + [book.get_title() for book in library.get_all_books()]
        selected_book_title = st.selectbox("Select a book", book_titles)
        key_selected_book_title = ut.clean_string(selected_book_title)
        pattern = st.text_input("Enter a pattern to search for (regex supported)")

        submitted = st.form_submit_button("Count occurences")
        if submitted:
            st.info(f"Searching for '{pattern}' in '{selected_book_title}'...")

            if pattern:
                if key_selected_book_title == "all_books":
                    total_pattern = ut.format_number(library.total_pattern(pattern))
                    st.success(f"Total number of occurences of '{pattern}' across all books: {total_pattern}")
                else:
                    # retrieve the book dictionary
                    selected_book = library.get_book(key_selected_book_title)

                    if selected_book:
                        pattern_count = ut.format_number(selected_book.count_pattern(pattern))
                        st.success(f"Number of occurences of '{pattern}' in '{selected_book_title}': {pattern_count}")
                    else:
                        st.error("Selected book not found.")
            else:
                st.error("Please enter a valid pattern.")


def main() -> None:
    """
    App entry point.
    """
    st.title(":books: Book Browser")
    storage.load_books()
    library = storage.build_library()

    tab1, tab2= st.tabs([":books: Available Books",  ":bar_chart: Statistics"])
    with tab1:
        display_books(library)
    with tab2:
        show_pattern_occurences(library)
        st.divider()
        display_operations_per_books(library)


if __name__ == "__main__":
    main()
