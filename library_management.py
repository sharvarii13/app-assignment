"""Experiment 1: Library Management System using OOP."""

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False

    def borrow(self):
        if self.is_borrowed:
            return False
        self.is_borrowed = True
        return True

    def return_book(self):
        if not self.is_borrowed:
            return False
        self.is_borrowed = False
        return True

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"{self.title} by {self.author} ({self.isbn}) - {status}"


class Patron:
    def __init__(self, name, patron_id):
        self.name = name
        self.patron_id = patron_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.borrow():
            self.borrowed_books.append(book)
            return True
        return False

    def return_book(self, book):
        if book in self.borrowed_books and book.return_book():
            self.borrowed_books.remove(book)
            return True
        return False


class Library:
    def __init__(self):
        self.books = {}
        self.patrons = {}

    def add_book(self, book):
        self.books[book.isbn] = book

    def register_patron(self, patron):
        self.patrons[patron.patron_id] = patron

    def borrow_book(self, patron_id, isbn):
        patron = self.patrons.get(patron_id)
        book = self.books.get(isbn)
        if not patron or not book:
            print("Patron or book not found.")
        elif patron.borrow_book(book):
            print(f"{patron.name} borrowed '{book.title}'.")
        else:
            print("Book is already borrowed.")

    def return_book(self, patron_id, isbn):
        patron = self.patrons.get(patron_id)
        book = self.books.get(isbn)
        if patron and book and patron.return_book(book):
            print(f"{patron.name} returned '{book.title}'.")
        else:
            print("Return could not be completed.")

    def display_books(self):
        for book in self.books.values():
            print(book)


if __name__ == "__main__":
    library = Library()
    library.add_book(Book("Python Basics", "John Smith", "B101"))
    library.add_book(Book("Clean Code", "Robert Martin", "B102"))
    library.register_patron(Patron("Ajay", "P01"))

    library.display_books()
    library.borrow_book("P01", "B101")
    library.return_book("P01", "B101")
    print("\nFinal book list:")
    library.display_books()
