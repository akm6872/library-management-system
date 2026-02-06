# Library Management System

A Python-based Library Management System built using Object-Oriented Programming (OOP) concepts, inspired by the BankApp architecture.

## Project Structure

```
LibraryApp/
│
├── main.py                     # Main application entry point
│
├── library/                    # Library module
│   ├── __init__.py
│   ├── library_abc.py         # Abstract base class for library items
│   ├── book.py                # Book class implementation
│   └── exceptions.py          # Custom exceptions
│
├── db/                        # Database module
│   └── database.py           # SQLite database handler
│
└── utils/                     # Utility modules
    ├── __init__.py
    └── menu.py               # Menu display utilities
```

## OOP Concepts Used

### 1. **Abstraction**
- `LibraryItem` is an abstract base class (ABC) that defines the interface for all library items
- Uses `@abstractmethod` decorator for `borrow_item()` and `return_item()` methods

### 2. **Inheritance**
- `Book` class inherits from `LibraryItem` abstract class
- Implements all abstract methods from the parent class
- Uses `super()` to call parent class constructor

### 3. **Encapsulation**
- Protected attributes (e.g., `_is_available`) with underscore prefix
- Public methods to access and modify object state
- Database operations encapsulated in `Database` class

### 4. **Polymorphism**
- `get_details()` method is overridden in `Book` class to add ISBN information
- Abstract methods implemented differently in concrete classes

### 5. **Exception Handling**
- Custom exception classes (`BookNotAvailableError`, `BookAlreadyReturnedError`, `BookNotFoundError`)
- Proper error handling with try-except blocks

## Features

1. **Borrow a Book** - Check out books from the library
2. **Return a Book** - Return borrowed books
3. **View Book Details** - Display detailed information about a specific book
4. **List All Books** - Show all books in the library with their availability status
5. **Database Persistence** - All transactions are stored in SQLite database

## How to Run

```bash
cd LibraryApp
python main.py
```

## Comparison with BankApp

| Feature | BankApp | LibraryApp |
|---------|---------|------------|
| Abstract Base Class | `Bank` | `LibraryItem` |
| Concrete Class | `SavingsAccount` | `Book` |
| Main Operations | deposit, withdraw | borrow_item, return_item |
| Custom Exception | `InsufficientFundsError` | `BookNotAvailableError`, etc. |
| Database | SQLite (bank.db) | SQLite (library.db) |
| Protected Attribute | `_balance` | `_is_available` |

## Sample Books

The system comes pre-loaded with 3 sample books:
- **B001**: Python Programming by John Smith
- **B002**: Data Structures by Jane Doe
- **B003**: Machine Learning by Bob Johnson

## Requirements

- Python 3.x
- sqlite3 (included in Python standard library)

## Future Enhancements

- Add member management system
- Implement due dates and late fees
- Add more item types (magazines, journals, etc.)
- Search functionality by title/author
- Generate reports and statistics
