from db.database import Database
from library.library_abc import LibraryItem
from library.exceptions import BookNotAvailableError, BookAlreadyReturnedError

class Book(LibraryItem):
    """Book class that inherits from LibraryItem"""
    
    def __init__(self, item_id, title, author, isbn):
        super().__init__(item_id, title, author)
        self.isbn = isbn
        self.db = Database()
        self.db.insert_book(item_id, title, author, isbn, self._is_available)

    def borrow_item(self):
        """Borrow a book"""
        if not self._is_available:
            raise BookNotAvailableError(f"Book '{self.title}' is not available for borrowing")
        
        self._is_available = False
        self.db.update_book_status(self.item_id, self._is_available)
        print(f"✓ Book '{self.title}' has been borrowed successfully")

    def return_item(self):
        """Return a book"""
        if self._is_available:
            raise BookAlreadyReturnedError(f"Book '{self.title}' is already in the library")
        
        self._is_available = True
        self.db.update_book_status(self.item_id, self._is_available)
        print(f"✓ Book '{self.title}' has been returned successfully")

    def get_details(self):
        """Get book details including ISBN"""
        base_details = super().get_details()
        return f"{base_details}, ISBN: {self.isbn}"
