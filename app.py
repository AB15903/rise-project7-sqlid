from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

# HTML template (basic login form)
login_form = """
<!doctype html>
<title>SQL Injection Demo</title>
<h2>{{ mode }} Login</h2>
<form method="post">
  Username: <input type="text" name="username"><br><br>
  Password: <input type="password" name="password"><br><br>
  <button type="submit">Login</button>
</form>
<p style="color:red;">{{ message }}</p>
<p><a href='/'>⬅ Back Home</a></p>
"""

# Database connection
def get_db():
    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row  # <-- makes rows behave like dicts
    return conn

# Home page
@app.route("/")
def index():
    return render_template("index.html") 
#"""
#<h2>SQL Injection Demo</h2>
#<p><a href='/vulnerable'>🔴 Try Vulnerable Login</a></p>
#<p><a href='/secure'>🟢 Try Secure Login</a></p>
#<p><a href='/users'>📃 View Users Table (Demo)</a></p>
#"""

# Show all users (for demo purposes)
@app.route("/users")
def show_users():
    conn = get_db()
    cursor = conn.execute("SELECT id, username, password FROM users")
    rows = cursor.fetchall()

    # Build a simple HTML table
    #table = "<h2>📋 Users Table (for demo)</h2><table border='1' cellpadding='5'>"
    #table += "<tr><th>ID</th><th>Username</th><th>Password</th></tr>"
    #for row in rows:
    #    table += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td></tr>"
    #table += "</table>"
    #table += "<p><a href='/'>⬅ Back Home</a></p>"
    return render_template("users.html", users=rows)#table


# Vulnerable login (SQLi possible)
@app.route("/vulnerable", methods=["GET", "POST"])
def vulnerable_login():
    message = ""
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # ❌ Vulnerable SQL query
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        cur = get_db().execute(query)
        user = cur.fetchone()

        if user:
            message = f"✅ Logged in as {user['username']}"
        else:
            message = "❌ Invalid credentials"

    return render_template("login.html", mode="Vulnerable", message=message)



# Secure login (Safe against SQLi)
@app.route("/secure", methods=["GET", "POST"])
def secure_login():
    message = ""
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # ✅ Secure query using parameterized statements
        cur = get_db().execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )
        user = cur.fetchone()

        if user:
            message = f"✅ Logged in as {user['username']}"
        else:
            message = "❌ Invalid credentials"

    return render_template("login.html", mode="Secure", message=message)



if __name__ == "__main__":
    app.run(debug=True)
