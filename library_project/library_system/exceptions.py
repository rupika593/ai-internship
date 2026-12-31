<<<<<<< HEAD
class LibraryError(Exception):
    #Base exception for library operations
    pass


class BookNotAvailableError(LibraryError):
    #Raised when a requested book is already checked out
    pass


class RecordNotFoundError(LibraryError):
    #Raised when a book ISBN or member ID does not exist
    pass
=======
class LibraryError(Exception):
    #Base exception for library operations
    pass


class BookNotAvailableError(LibraryError):
    #Raised when a requested book is already checked out
    pass


class RecordNotFoundError(LibraryError):
    #Raised when a book ISBN or member ID does not exist
    pass
>>>>>>> origin/main
