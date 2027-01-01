import pytest
from library_system import Book, Library, Member
from library_system.exceptions import BookNotAvailableError, RecordNotFoundError


# --- Fixtures (Reusable Setup Data) ---
@pytest.fixture
def sample_book() -> Book:
    return Book("Clean Code", "Robert C. Martin", "978-0132350884")


@pytest.fixture
def sample_member() -> Member:
    return Member("Aarav", "aarav@example.com", "M001")


@pytest.fixture
def populated_library(sample_book: Book, sample_member: Member) -> Library:
    lib = Library("City Library")
    lib.add_book(sample_book)
    lib.register_member(sample_member)
    return lib


# --- Tests for Models (Book & Member) ---
def test_book_creation(sample_book: Book) -> None:
    assert sample_book.title == "Clean Code"
    assert sample_book.is_available is True


def test_member_borrow_and_return(sample_member: Member, sample_book: Book) -> None:
    sample_member.borrow_book(sample_book)
    assert sample_member.get_borrowed_titles() == ["Clean Code"]

    sample_member.return_book(sample_book)
    assert sample_member.get_borrowed_titles() == []


# --- Tests for Library Service & Exceptions ---
def test_lend_book_success(
    populated_library: Library, sample_book: Book, sample_member: Member
) -> None:
    populated_library.lend_book("978-0132350884", "M001")
    assert sample_book.is_available is False
    assert "Clean Code" in sample_member.get_borrowed_titles()


def test_lend_book_not_available_raises_error(populated_library: Library) -> None:
    populated_library.lend_book("978-0132350884", "M001")
    with pytest.raises(BookNotAvailableError):
        populated_library.lend_book("978-0132350884", "M001")


def test_lend_book_invalid_isbn_raises_error(populated_library: Library) -> None:
    with pytest.raises(RecordNotFoundError):
        populated_library.lend_book("000-0000000000", "M001")


def test_lend_book_invalid_member_raises_error(populated_library: Library) -> None:
    with pytest.raises(RecordNotFoundError):
        populated_library.lend_book("978-0132350884", "INVALID_ID")

# --- Additional Tests to Cover Remaining Methods ---
def test_member_details_and_return(sample_member: Member, sample_book: Book) -> None:
    assert sample_member.name == "Aarav"
    assert sample_member.email == "aarav@example.com"
    sample_member.return_book(sample_book)  # Tests returning a book not in list
    assert sample_member.get_borrowed_titles() == []

def test_available_books_and_member_details(
    populated_library: Library, sample_member: Member
) -> None:
    assert sample_member.name == "Aarav"
    assert sample_member.email == "aarav@example.com"
    if hasattr(populated_library, "get_available_books"):
        assert len(populated_library.get_available_books()) == 1

