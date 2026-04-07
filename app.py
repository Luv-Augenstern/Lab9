from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database model for read books
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    author = db.Column(db.String(200), nullable=False)
    name = db.Column(db.String(200), nullable=False)

# Create database tables (runs once)
with app.app_context():
    db.create_all()

# Home page: show all books + handle adding
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        author = request.form['author']
        name = request.form['name']
        new_book = Book(author=author, name=name)
        db.session.add(new_book)
        db.session.commit()
        return redirect(url_for('index'))
    books = Book.query.all()
    return render_template('index.html', books=books)

# Clear all records
@app.route('/clear')
def clear():
    Book.query.delete()
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)