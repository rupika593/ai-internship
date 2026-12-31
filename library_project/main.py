<<<<<<< HEAD
import logging
from library_system import Book, Library, Member
from library_system.exceptions import LibraryError

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def main() -> None:
    lib = Library("City Library")
    b1 = Book("Clean Code", "Robert C. Martin", "978-0132350884")
    m1 = Member("Aarav", "aarav@example.com", "M001")

    lib.add_book(b1)
    lib.register_member(m1)

    try:
        lib.lend_book("978-0132350884", "M001")
        # Triggering a custom exception on purpose to verify error handling
        lib.lend_book("978-0132350884", "M001")
    except LibraryError as err:
        logging.error("Transaction failed: %s", err)


if __name__ == "__main__":
    main()
=======
import logging
from library_system import Book, Library, Member
from library_system.exceptions import LibraryError

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def main() -> None:
    lib = Library("City Library")
    b1 = Book("Clean Code", "Robert C. Martin", "978-0132350884")
    m1 = Member("Aarav", "aarav@example.com", "M001")

    lib.add_book(b1)
    lib.register_member(m1)

    try:
        lib.lend_book("978-0132350884", "M001")
        # Triggering a custom exception on purpose to verify error handling
        lib.lend_book("978-0132350884", "M001")
    except LibraryError as err:
        logging.error("Transaction failed: %s", err)


if __name__ == "__main__":
    main()
>>>>>>> origin/main
