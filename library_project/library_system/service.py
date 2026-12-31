<<<<<<< HEAD
import logging
from .exceptions import BookNotAvailableError, RecordNotFoundError
from .models import Book, Member

logger = logging.getLogger(__name__)


class Library:
    def __init__(self, name: str) -> None:
        self.name = name
        self._books: dict[str, Book] = {}
        self._members: dict[str, Member] = {}

    def add_book(self, book: Book) -> None:
        self._books[book.isbn] = book
        logger.info("Added book: %s (ISBN: %s)", book.title, book.isbn)

    def register_member(self, member: Member) -> None:
        self._members[member.member_id] = member
        logger.info("Registered member: %s (%s)", member.name, member.member_id)

    def lend_book(self, isbn: str, member_id: str) -> None:
        book = self._books.get(isbn)
        member = self._members.get(member_id)

        if not book:
            raise RecordNotFoundError(f"Book with ISBN {isbn} not found.")
        if not member:
            raise RecordNotFoundError(f"Member with ID {member_id} not found.")
        if not book.is_available:
            raise BookNotAvailableError(f"'{book.title}' is already borrowed.")

        book.is_available = False
        member.borrow_book(book)
        logger.info("Lent '%s' to %s", book.title, member.name)
=======
import logging
from .exceptions import BookNotAvailableError, RecordNotFoundError
from .models import Book, Member

logger = logging.getLogger(__name__)


class Library:
    def __init__(self, name: str) -> None:
        self.name = name
        self._books: dict[str, Book] = {}
        self._members: dict[str, Member] = {}

    def add_book(self, book: Book) -> None:
        self._books[book.isbn] = book
        logger.info("Added book: %s (ISBN: %s)", book.title, book.isbn)

    def register_member(self, member: Member) -> None:
        self._members[member.member_id] = member
        logger.info("Registered member: %s (%s)", member.name, member.member_id)

    def lend_book(self, isbn: str, member_id: str) -> None:
        book = self._books.get(isbn)
        member = self._members.get(member_id)

        if not book:
            raise RecordNotFoundError(f"Book with ISBN {isbn} not found.")
        if not member:
            raise RecordNotFoundError(f"Member with ID {member_id} not found.")
        if not book.is_available:
            raise BookNotAvailableError(f"'{book.title}' is already borrowed.")

        book.is_available = False
        member.borrow_book(book)
        logger.info("Lent '%s' to %s", book.title, member.name)
>>>>>>> origin/main
