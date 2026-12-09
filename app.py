from flask import Flask, render_template, request, redirect
from database import get_db, init_db

app = Flask(__name__)
init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        conn = get_db()
        try:
            conn.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", (name, email, password))
            conn.commit()
        except:
            pass
        conn.close()
        return "Registration Successful! <br><a href='/login'>Login Now</a>"
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password)).fetchone()
        conn.close()
        if user:
            return redirect('/books')
        else:
            return "Wrong Email / Password! <a href='/login'>Try Again</a>"
    return render_template('login.html')

@app.route('/books')
def books():
    conn = get_db()
    all_books = conn.execute("SELECT * FROM books").fetchall()
    conn.close()
    return render_template('books.html', books=all_books)

@app.route('/donate', methods=['GET', 'POST'])
def donate():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        price = request.form.get('price', 'Free')
        donor = request.form.get('donor', 'Anonymous')
        conn = get_db()
        conn.execute("INSERT INTO books (title, author, price, donor) VALUES (?, ?, ?, ?)", (title, author, price, donor))
        conn.commit()
        conn.close()
        return "Thank You! Book Donated! <br><a href='/books'>View Books</a>"
    return render_template('donate.html')
@app.route('/buy/<int:book_id>')
def buy(book_id):
    conn = get_db()
    try:
        conn.execute("UPDATE books SET status='Sold' WHERE id=?", (book_id,))
        conn.commit()
    except:
        pass
    conn.close()
    return "Book Bought Successfully! 🎉 <br><br><a href='/books'>Back to Books</a>"

@app.route('/return/<int:book_id>')
def return_book(book_id):
    conn = get_db()
    try:
        conn.execute("UPDATE books SET status='Available' WHERE id=?", (book_id,))
        conn.commit()
    except:
        pass
    conn.close()
    return "Book Returned Successfully! <br><br><a href='/books'>Back to Books</a>"

if __name__ == '__main__':
    app.run(debug=True)
