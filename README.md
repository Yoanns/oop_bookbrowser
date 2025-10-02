# Book Browser

A Streamlit-based application for browsing and analyzing text from Project Gutenberg books using object-oriented programming principles.

## Features

- Display list of available books with metadata (title, author, release date, etc.)
- Calculate and display statistics for each book:
  - Word count
  - Line count
  - Space count
  - Character count
- Search for patterns (with regex support) across all books or in specific books
- Clean and modern UI using Streamlit

## Project Structure

```
.
├── books/                # Directory containing Project Gutenberg books in .txt format
├── books.json            # Generated JSON file storing book metadata and content
├── main.py               # Main application entry point and UI components
├── models.py             # Book and Library class definitions
├── storage.py            # Functions for loading and managing books
└── utils.py              # Utility functions for string formatting
```

## Requirements

```
streamlit
```

## Installation

1. Clone this repository:
```bash
git clone https://github.com/Yoanns/oop_bookbrowser.git
cd oop_bookbrowser
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Place Project Gutenberg .txt books in the `books/` directory

## Usage

Run the application:

```bash
streamlit run main.py
```

The application will:
1. Load books from the `books/` directory
2. Extract metadata and content
3. Save to `books.json`
4. Launch the web interface

## License

The books used in this project are from Project Gutenberg and are in the public domain.