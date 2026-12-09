from database import get_db
books = [
    ("10th Maths Textbook", "Karnataka Board", "0", "Pavitra"),
    ("10th Science Textbook", "Karnataka Board", "0", "Pavitra"),
    ("10th Kannada Textbook", "Karnataka Board", "0", "Pavitra"),
    ("10th English Textbook", "Karnataka Board", "0", "Pavitra"),
    ("10th Social Science", "Karnataka Board", "0", "Pavitra"),
    ("PUC Physics", "NCERT", "0", "Pavitra"),
    ("PUC Chemistry", "NCERT", "0", "Pavitra"),
    ("PUC Maths", "NCERT", "0", "Pavitra"),
    ("PUC Biology", "NCERT", "0", "Pavitra"),
    ("English Grammar", "Wren & Martin", "0", "Pavitra"),
    ("Atomic Habits", "James Clear", "199", "Pavitra"),
    ("Rich Dad Poor Dad", "Robert Kiyosaki", "199", "Pavitra"),
    ("Harry Potter", "J K Rowling", "299", "Pavitra"),
    ("The Alchemist", "Paulo Coelho", "149", "Pavitra"),
    ("Ikigai", "Hector Garcia", "199", "Pavitra"),
    ("BCA Python", "VTU", "149", "Pavitra"),
    ("BCA Java", "VTU", "300", "Pavitra"),
    ("BCA DBMS", "VTU", "250", "Pavitra"),
    ("Wings of Fire", "APJ Abdul Kalam", "99", "Pavitra"),
    ("You Can Win", "Shiv Khera", "129", "Pavitra"),
]
conn = get_db()
conn.execute("DELETE FROM books")
for title, author, price, donor in books:
    conn.execute("INSERT INTO books (title, author, price, donor) VALUES (?, ?, ?, ?)", (title, author, price, donor))
conn.commit()
conn.close()
print("20 Books Available!")
