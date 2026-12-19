import os
import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lostfound.db")

def query(sql, values=()):
    db = sqlite3.connect(DB)
    rows = db.execute(sql, values).fetchall()
    db.commit()
    db.close()
    return rows

query("CREATE TABLE IF NOT EXISTS items (item TEXT, place TEXT, status TEXT, contact TEXT)")

@app.route("/")
def home():
    q = request.args.get("q", "")
    items = query("SELECT * FROM items WHERE item LIKE ?", (f"%{q}%",))
    return render_template("home.html", items=items)

@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        f = request.form
        query("INSERT INTO items VALUES (?, ?, ?, ?)",
              (f["item"], f["place"], f["status"], f["contact"]))
        return redirect("/")
    return render_template("report.html")

if __name__ == "__main__":
    app.run(debug=True)