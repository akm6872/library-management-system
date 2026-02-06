from abc import ABC, abstractmethod

class LibraryItem(ABC):
    """Abstract base class for library items"""
    
    def __init__(self, item_id, title, author):
        self.item_id = item_id
        self.title = title
        self.author = author
        self._is_available = True  # protected attribute

    @abstractmethod
    def borrow_item(self):
        """Method to borrow an item"""
        pass 
    
    @abstractmethod
    def return_item(self):
        """Method to return an item"""
        pass 
    
    def is_available(self):
        """Check if item is available"""
        return self._is_available
    
    def get_details(self):
        """Get item details"""
        status = "Available" if self._is_available else "Borrowed"
        return f"ID: {self.item_id}, Title: {self.title}, Author: {self.author}, Status: {status}"
