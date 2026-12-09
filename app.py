from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(host="localhost", user="root", password="pavi2007", database="digital_library")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        db = get_db()
        cur = db.cursor()
        cur.execute("INSERT INTO users (name, email, password) VALUES (%s,%s,%s)", (name, email, password))
        db.commit()
        db.close()
        return "Registration Successful! <br><a href='/login'>Login Now</a>"
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        db = get_db()
        cur = db.cursor()
        cur.execute("SELECT * FROM users WHERE email=%s AND password=%s", (email, password))
        user = cur.fetchone()
        db.close()
        if user:
            return redirect('/books')
        return "Invalid Email or Password! <br><a href='/login'>Try Again</a>"
    return render_template('login.html')

@app.route('/books')
def books():
    search = request.args.get('search', '')
    db = get_db()
    cur = db.cursor()
    if search:
        cur.execute("SELECT * FROM books WHERE title LIKE %s OR author LIKE %s", ('%'+search+'%', '%'+search+'%'))
    else:
        cur.execute("SELECT * FROM books")
    all_books = cur.fetchall()
    db.close()
    return render_template('books.html', books=all_books)

@app.route('/borrow/<int:book_id>')
def borrow_book(book_id):
    db = get_db()
    cur = db.cursor()
    cur.execute("UPDATE books SET status='Borrowed' WHERE id=%s", (book_id,))
    db.commit()
    db.close()
    return "Book Borrowed Successfully! <br><a href='/books'>Back to Books</a>"

@app.route('/return/<int:book_id>')
def return_book(book_id):
    db = get_db()
    cur = db.cursor()
    cur.execute("UPDATE books SET status='Available' WHERE id=%s", (book_id,))
    db.commit()
    db.close()
    return "Book Returned Successfully! <br><a href='/books'>Back to Books</a>"

@app.route('/donate', methods=['GET', 'POST'])
def donate():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        donor = request.form['donor']
        price = request.form['price']
        db = get_db()
        cur = db.cursor()
        cur.execute("INSERT INTO books (title, author, donated_by, price, status) VALUES (%s,%s,%s,%s,'Available')", (title, author, donor, price))
        db.commit()
        db.close()
        return "Thank You! Book Donated Successfully! <br><a href='/books'>View Books</a>"
    return render_template('donate.html')

@app.route('/buy/<int:book_id>')
def buy_book(book_id):
    db = get_db()
    cur = db.cursor()
    cur.execute("UPDATE books SET status='Sold' WHERE id=%s", (book_id,))
    db.commit()
    db.close()
    return "Book Purchased Successfully! <br><a href='/books'>Back to Books</a>"
    