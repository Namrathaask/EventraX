from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Database setup
def init_db():
    conn = sqlite3.connect("events.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS events (
                    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    date TEXT NOT NULL,
                    description TEXT NOT NULL)''')
    c.execute('''CREATE TABLE IF NOT EXISTS registrations (
                    reg_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_id INTEGER,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    FOREIGN KEY(event_id) REFERENCES events(event_id))''')
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect("events.db")
    c = conn.cursor()
    c.execute("SELECT * FROM events")
    events = c.fetchall()
    conn.close()
    return render_template("index.html", events=events)

@app.route("/add_event", methods=["GET", "POST"])
def add_event():
    if request.method == "POST":
        name = request.form["name"]
        date = request.form["date"]
        desc = request.form["desc"]

        conn = sqlite3.connect("events.db")
        c = conn.cursor()
        c.execute("INSERT INTO events (name, date, description) VALUES (?, ?, ?)", (name, date, desc))
        conn.commit()
        conn.close()
        return redirect("/")
    return render_template("add_event.html")

@app.route("/register/<int:event_id>", methods=["GET", "POST"])
def register(event_id):
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]

        conn = sqlite3.connect("events.db")
        c = conn.cursor()
        c.execute("INSERT INTO registrations (event_id, name, email) VALUES (?, ?, ?)", (event_id, name, email))
        conn.commit()
        conn.close()
        return redirect("/")
    return render_template("register.html", event_id=event_id)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
