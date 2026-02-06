from library.book import Book 
from library.exceptions import BookNotAvailableError, BookAlreadyReturnedError
from utils.menu import show_menu
from db.database import Database

def main():
    """Main function to run the library management system"""
    
    print("\n" + "="*50)
    print(" Welcome to the Library Management System!")
    print("="*50)
    
    # Initialize some sample books
    books = {}
    books['B001'] = Book('B001', 'Python Programming', 'John Smith', '978-0-123456-78-9')
    books['B002'] = Book('B002', 'Data Structures', 'Jane Doe', '978-0-234567-89-0')
    books['B003'] = Book('B003', 'Machine Learning', 'Bob Johnson', '978-0-345678-90-1')
    
    print("\n✓ Library initialized with 3 books")
    
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-5): ").strip()

        try:
            if choice == "1":
                # Borrow a book
                print("\n--- Borrow a Book ---")
                book_id = input("Enter Book ID (e.g., B001): ").strip()
                
                if book_id in books:
                    books[book_id].borrow_item()
                else:
                    print(f"✗ Error: Book with ID '{book_id}' not found")
                    
            elif choice == "2":
                # Return a book
                print("\n--- Return a Book ---")
                book_id = input("Enter Book ID (e.g., B001): ").strip()
                
                if book_id in books:
                    books[book_id].return_item()
                else:
                    print(f"✗ Error: Book with ID '{book_id}' not found")
                    
            elif choice == "3":
                # View book details
                print("\n--- View Book Details ---")
                book_id = input("Enter Book ID (e.g., B001): ").strip()
                
                if book_id in books:
                    print(f"\n{books[book_id].get_details()}")
                else:
                    print(f"✗ Error: Book with ID '{book_id}' not found")
                    
            elif choice == "4":
                # List all books
                print("\n--- All Books in Library ---")
                if books:
                    for book in books.values():
                        print(f"  • {book.get_details()}")
                else:
                    print("No books in the library")
                    
            elif choice == "5":
                print("\n" + "="*50)
                print(" Thank you for using the Library Management System!")
                print("="*50)
                break
                
            else:
                print("✗ Invalid choice! Please enter a number between 1 and 5")

        except BookNotAvailableError as e:
            print(f"✗ Error: {e}")
            
        except BookAlreadyReturnedError as e:
            print(f"✗ Error: {e}")

        except ValueError as e:
            print(f"✗ Invalid input: {e}")
        
        except Exception as e:
            print(f"✗ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
