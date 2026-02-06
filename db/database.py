import sqlite3 

class Database:
    """Database handler for library management system"""

    def __init__(self):
        self.conn = sqlite3.connect("library.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        """Create books table if it doesn't exist"""
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS 
                            books(
                                item_id TEXT PRIMARY KEY, 
                                title TEXT, 
                                author TEXT, 
                                isbn TEXT,
                                is_available INTEGER
                            )""")
        self.conn.commit()

    def insert_book(self, item_id, title, author, isbn, is_available):
        """Insert a new book into the database"""
        try:
            self.cursor.execute("""INSERT INTO books(item_id, title, author, isbn, is_available) 
                                VALUES (?, ?, ?, ?, ?)""", 
                                (item_id, title, author, isbn, int(is_available)))
            self.conn.commit()
        except sqlite3.IntegrityError:
            # Book already exists, just update it
            self.update_book_status(item_id, is_available)

    def update_book_status(self, item_id, is_available):
        """Update book availability status"""
        self.cursor.execute("""UPDATE books SET is_available = ? WHERE item_id = ?""", 
                           (int(is_available), item_id))
        self.conn.commit()
    
    def get_book_status(self, item_id):
        """Get book availability status"""
        self.cursor.execute("""SELECT is_available FROM books WHERE item_id = ?""", (item_id,))
        result = self.cursor.fetchone()
        return bool(result[0]) if result else None
    
    def get_all_books(self):
        """Get all books from the database"""
        self.cursor.execute("""SELECT * FROM books""")
        return self.cursor.fetchall()
    
    def close(self):
        """Close database connection"""
        self.conn.close()
