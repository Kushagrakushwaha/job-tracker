from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secretkey123"

DB_NAME = "database.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            role TEXT,
            status TEXT,
            applied_date TEXT,
            location TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

def login_required():
    return "user" in session

# LOGIN
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE username=? AND password=?", (username,password)).fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/")
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

# DASHBOARD
@app.route("/")
def dashboard():
    if not login_required():
        return redirect("/login")

    conn = get_db()
    total = conn.execute("SELECT COUNT(*) FROM applications").fetchone()[0]
    conn.close()
    return render_template("dashboard.html", total=total)

# APPLICATIONS LIST
@app.route("/applications")
def applications():
    if not login_required():
        return redirect("/login")

    conn = get_db()
    apps = conn.execute("SELECT * FROM applications ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("applications.html", apps=apps)

# ADD APPLICATION
@app.route("/add", methods=["GET","POST"])
def add_application():
    if not login_required():
        return redirect("/login")

    if request.method == "POST":
        company = request.form.get("company")
        role = request.form.get("role")
        status = request.form.get("status")
        date = request.form.get("date")
        location = request.form.get("location")

        conn = get_db()
        conn.execute("""
            INSERT INTO applications 
            (company_name, role, status, applied_date, location)
            VALUES (?, ?, ?, ?, ?)
        """, (company, role, status, date, location))
        conn.commit()
        conn.close()

        return redirect("/applications")

    return render_template("add_application.html")

# DELETE
@app.route("/delete/<int:id>")
def delete(id):
    if not login_required():
        return redirect("/login")

    conn = get_db()
    conn.execute("DELETE FROM applications WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/applications")

# UPDATE
@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    if not login_required():
        return redirect("/login")

    company = request.form["company"]
    role = request.form["role"]
    status = request.form["status"]
    date = request.form["date"]
    location = request.form["location"]

    conn = get_db()
    conn.execute("""
        UPDATE applications
        SET company_name=?, role=?, status=?, applied_date=?, location=?
        WHERE id=?
    """, (company, role, status, date, location, id))
    conn.commit()
    conn.close()

    return redirect("/applications")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)