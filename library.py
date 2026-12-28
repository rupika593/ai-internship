# 1. Book Class: Stores details of a single book
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False


# 2. Member Class: Stores details of a library user
class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []


# 3. Library Class: Manages all books and members
class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)
        print("Added book:", book.title)

    def register_member(self, member):
        self.members.append(member)
        print("Registered member:", member.name)

    def show_available_books(self):
        print("\n--- Available Books ---")
        found = False
        for book in self.books:
            if book.is_borrowed == False:
                print(book.book_id, "-", book.title, "by", book.author)
                found = True
        if not found:
            print("No books currently available.")

    def borrow_book(self, member_id, book_id):
        found_member = None
        for m in self.members:
            if m.member_id == member_id:
                found_member = m

        found_book = None
        for b in self.books:
            if b.book_id == book_id:
                found_book = b

        if found_member == None:
            print("Member not found!")
        elif found_book == None:
            print("Book not found!")
        elif found_book.is_borrowed == True:
            print("Sorry, book is already borrowed!")
        else:
            found_book.is_borrowed = True
            found_member.borrowed_books.append(found_book)
            print(found_member.name, "borrowed", found_book.title)

    def return_book(self, member_id, book_id):
        for m in self.members:
            if m.member_id == member_id:
                for b in m.borrowed_books:
                    if b.book_id == book_id:
                        b.is_borrowed = False
                        m.borrowed_books.remove(b)
                        print(m.name, "returned", b.title)
                        return
        print("Could not return book. Check member ID or book ID.")


# --- Interactive Menu ---
my_library = Library()

# Pre-load a few AI books and a sample member so you can test right away
my_library.add_book(Book("B1", "Deep Learning with Python", "François Chollet"))
my_library.add_book(Book("B2", "Hands-On Machine Learning", "Aurélien Géron"))
my_library.register_member(Member("M1", "Aarav"))

while True:
    print("\n===== Library Menu =====")
    print("1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Show Available Books")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        b_id = input("Enter Book ID (e.g., B3): ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        my_library.add_book(Book(b_id, title, author))

    elif choice == "2":
        m_id = input("Enter Member ID (e.g., M1): ")
        b_id = input("Enter Book ID to borrow: ")
        my_library.borrow_book(m_id, b_id)

    elif choice == "3":
        m_id = input("Enter Member ID (e.g., M1): ")
        b_id = input("Enter Book ID to return: ")
        my_library.return_book(m_id, b_id)

    elif choice == "4":
        my_library.show_available_books()

    elif choice == "5":
        print("Exiting Library System. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
