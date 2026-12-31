<<<<<<< HEAD
from dataclasses import dataclass


@dataclass
class Book:
    title: str
    author: str
    isbn: str
    is_available: bool = True


class Person:
    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email


class Member(Person):
    def __init__(self, name: str, email: str, member_id: str) -> None:
        super().__init__(name, email)
        self.member_id = member_id
        self._borrowed_books: list[Book] = []

    def borrow_book(self, book: Book) -> None:
        self._borrowed_books.append(book)

    def return_book(self, book: Book) -> None:
        if book in self._borrowed_books:
            self._borrowed_books.remove(book)

    def get_borrowed_titles(self) -> list[str]:
        return [book.title for book in self._borrowed_books]
=======
from dataclasses import dataclass


@dataclass
class Book:
    title: str
    author: str
    isbn: str
    is_available: bool = True


class Person:
    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email


class Member(Person):
    def __init__(self, name: str, email: str, member_id: str) -> None:
        super().__init__(name, email)
        self.member_id = member_id
        self._borrowed_books: list[Book] = []

    def borrow_book(self, book: Book) -> None:
        self._borrowed_books.append(book)

    def return_book(self, book: Book) -> None:
        if book in self._borrowed_books:
            self._borrowed_books.remove(book)

    def get_borrowed_titles(self) -> list[str]:
        return [book.title for book in self._borrowed_books]
>>>>>>> origin/main
