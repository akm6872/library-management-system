class BookNotAvailableError(Exception):
    """Exception raised when a book is not available for borrowing"""
    pass

class BookAlreadyReturnedError(Exception):
    """Exception raised when trying to return a book that's already returned"""
    pass

class BookNotFoundError(Exception):
    """Exception raised when a book is not found in the library"""
    pass
