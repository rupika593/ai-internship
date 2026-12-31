<<<<<<< HEAD
# Library Management System


## UML Class Diagram

```mermaid
classDiagram
    class Person {
        +str name
        +str email
    }

    class Member {
        +str member_id
        -list~Book~ _borrowed_books
        +borrow_book(book: Book) None
        +return_book(book: Book) None
        +get_borrowed_titles() list~str~
    }

    class Book {
        <<dataclass>>
        +str title
        +str author
        +str isbn
        +bool is_available
    }

    class Library {
        +str name
        -dict~str, Book~ _books
        -dict~str, Member~ _members
        +add_book(book: Book) None
        +register_member(member: Member) None
        +lend_book(isbn: str, member_id: str) None
    }

    Person <|-- Member : inherits
    Library o-- Book : manages
    Library o-- Member : manages
    Member --> Book : borrows
```
=======
# Library Management System


## UML Class Diagram

```mermaid
classDiagram
    class Person {
        +str name
        +str email
    }

    class Member {
        +str member_id
        -list~Book~ _borrowed_books
        +borrow_book(book: Book) None
        +return_book(book: Book) None
        +get_borrowed_titles() list~str~
    }

    class Book {
        <<dataclass>>
        +str title
        +str author
        +str isbn
        +bool is_available
    }

    class Library {
        +str name
        -dict~str, Book~ _books
        -dict~str, Member~ _members
        +add_book(book: Book) None
        +register_member(member: Member) None
        +lend_book(isbn: str, member_id: str) None
    }

    Person <|-- Member : inherits
    Library o-- Book : manages
    Library o-- Member : manages
    Member --> Book : borrows
```
>>>>>>> origin/main
