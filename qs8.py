import csv
import os

class Book:
    def __init__(self, book_id, title, author, available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

class Library:
    def __init__(self, filename="books.csv"):
        self.filename = filename
        self.books = []
        self.load_books()

    def load_books(self):
        if not os.path.exists(self.filename):
            return
        try:
            with open(self.filename, "r", newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    book = Book(row["book_id"], row["title"], row["author"], row["available"] == "True")
                    self.books.append(book)
        except Exception as e:
            print("Error loading books:", e)

    def save_books(self):
        try:
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["book_id", "title", "author", "available"])
                for book in self.books:
                    writer.writerow([book.book_id, book.title, book.author, book.available])
        except Exception as e:
            print("Error saving books:", e)

    def add_book(self, book):
        self.books.append(book)
        self.save_books()

    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow_book(self, title):
        book = self.search_book(title)
        if book and book.available:
            book.available = False
            self.save_books()
            print("Book borrowed successfully.")
        elif book:
            print("Book is already borrowed.")
        else:
            print("Book not found.")

    def return_book(self, title):
        book = self.search_book(title)
        if book and not book.available:
            book.available = True
            self.save_books()
            print("Book returned successfully.")
        elif book:
            print("Book was not borrowed.")
        else:
            print("Book not found.")

    def display_books(self):
        if not self.books:
            print("No books available.")
            return
        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(f"{book.book_id} | {book.title} | {book.author} | {status}")

library = Library()

while True:
    print("\nLibrary Menu")
    print("1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. Display Books")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        book_id = input("Enter book id: ")
        title = input("Enter title: ")
        author = input("Enter author: ")
        library.add_book(Book(book_id, title, author))
    elif choice == "2":
        title = input("Enter book title to borrow: ")
        library.borrow_book(title)
    elif choice == "3":
        title = input("Enter book title to return: ")
        library.return_book(title)
    elif choice == "4":
        title = input("Enter book title to search: ")
        book = library.search_book(title)
        if book:
            print(f"Found: {book.book_id}, {book.title}, {book.author}, Available: {book.available}")
        else:
            print("Book not found.")
    elif choice == "5":
        library.display_books()
    elif choice == "6":
        break
    else:
        print("Invalid choice.")