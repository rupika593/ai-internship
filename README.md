# ai-internship
## UML Class Diagram

```mermaid
classDiagram
    class Library {
        +list books
        +list members
        +__init__()
        +add_book(book)
        +register_member(member)
        +show_available_books()
        +borrow_book(member_id, book_id)
        +return_book(member_id, book_id)
    }

    class Book {
        +str book_id
        +str title
        +str author
        +bool is_borrowed
        +__init__(book_id, title, author)
    }

    class Member {
        +str member_id
        +str name
        +list borrowed_books
        +__init__(member_id, name)
    }

    Library "1" --> "0..*" Book : manages
    Library "1" --> "0..*" Member : registers
    Member "0..1" --> "0..*" Book : borrows
```
