from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# ---------- Database connection ----------
db = mysql.connector.connect(
    host="localhost",
    user="root",                # change if needed
    password="Zxcv@400",   # <-- your MySQL password here
    database="student_db"
)
cursor = db.cursor(dictionary=True)

# ---------- Routes ----------
@app.route('/', methods=['GET', 'POST'])
def index():
    search_query = ""
    if request.method == 'POST':
        search_query = request.form['search']
        cursor.execute(
            "SELECT * FROM students WHERE name LIKE %s OR course LIKE %s",
            (f"%{search_query}%", f"%{search_query}%")
        )
    else:
        cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    return render_template("index.html", students=students, search=search_query)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        roll = request.form['roll_no']
        name = request.form['name']
        age = request.form['age']
        course = request.form['course']
        marks = request.form['marks']
        cursor.execute(
            "INSERT INTO students (roll_no, name, age, course, marks) VALUES (%s,%s,%s,%s,%s)",
            (roll, name, age, course, marks)
        )
        db.commit()
        return redirect('/')
    return render_template("add.html")

@app.route('/edit/<int:roll_no>', methods=['GET', 'POST'])
def edit(roll_no):
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        course = request.form['course']
        marks = request.form['marks']
        cursor.execute(
            "UPDATE students SET name=%s, age=%s, course=%s, marks=%s WHERE roll_no=%s",
            (name, age, course, marks, roll_no)
        )
        db.commit()
        return redirect('/')
    else:
        cursor.execute("SELECT * FROM students WHERE roll_no=%s", (roll_no,))
        student = cursor.fetchone()
        return render_template("edit.html", student=student)

@app.route('/delete/<int:roll_no>')
def delete(roll_no):
    cursor.execute("DELETE FROM students WHERE roll_no=%s", (roll_no,))
    db.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
