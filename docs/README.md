# SQL Injection Demo (Flask + SQLite)

This project demonstrates how **SQL Injection** works in a vulnerable login form, and how to fix it using **parameterized queries**.

---

## 📌 Features

* 🔴 **Vulnerable Login** – unsafe query, allows SQL Injection.
* 🟢 **Secure Login** – uses parameterized queries (safe).
* 📃 **View Users Table** – shows sample users in the database.

---

## 🗂 Project Structure

```
.
├── app.py            # Flask web app
├── init_db.py        # Script to create and seed users.db
├── users.db          # SQLite database (auto-created)
├── templates/        # (optional: if using HTML files instead of inline templates)
├── README.md         # Project documentation
```

---

## ⚙️ Setup Instructions

1. **Clone this repo / copy files**

   ```bash
   git clone <your-repo-url>
   cd sql-injection-demo
   ```

2. **Create virtual environment (optional but recommended)**

   ```bash
   python -m venv venv
   source venv/bin/activate   # (Linux/Mac)
   venv\Scripts\activate      # (Windows)
   ```

3. **Install dependencies**

   ```bash
   pip install flask
   ```

4. **Initialize database**

   ```bash
   python init_db.py
   ```

5. **Run the Flask app**

   ```bash
   python app.py
   ```

6. Open browser → [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 👤 Sample Users

| Username | Password    |
| -------- | ----------- |
| admin    | admin123    |
| user     | user123     |
| demo     | welcome!123 |

---

## 🧪 How the Vulnerable Login Works

The **vulnerable login** directly injects user input into the SQL query:

```python
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
```

So if the input is:

* **Username:** `' OR '1'='1' --`
* **Password:** *(leave blank)*

The query becomes:

```sql
SELECT * FROM users WHERE username='' OR '1'='1' --' AND password=''
```

✅ This always returns true → attacker logs in as the first user (e.g., admin).

---

## 🛡 Secure Login

The **secure login** uses parameterized queries:

```python
cur = db.execute(
    "SELECT * FROM users WHERE username=? AND password=?",
    (username, password)
)
```

Here, inputs are treated as **data**, not code → SQL Injection is blocked.

---

## 📷 Demo Screenshots (to add)

* Normal login (✅ success with correct credentials)
* Failed login (❌ wrong password)
* Vulnerable login exploited with SQLinjection (✅ logged in without password)
* Explain:
“Even though I didn’t enter the real password, the query became:

SELECT * FROM users WHERE username='' OR '1'='1' --' AND password=''


Since 1=1 is always true, it logs me in as the first user in the table — admin.”
* Secure login rejecting SQLinjection (❌ invalid credentials)
* Explain:
“Here, parameterized queries prevent SQL from being modified. The input is treated as data, not as part of the query.”

---

## 🚀 Takeaways

* SQL Injection is one of the **most common web security risks**.
* Vulnerable login = easy to bypass (unsafe).
* Secure login = safe from injection.
* Always use **parameterized queries / prepared statements**.
* Never trust user input.

---

## 📜 License

Free to use for **educational purposes only**.
