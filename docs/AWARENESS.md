# SQL Injection: What it is and how to prevent it


**Core idea:** When user input is mixed directly into SQL strings, the database may interpret parts of that input as SQL code. Parameterized queries prevent this by keeping data and code separate.


## Prevention Checklist
- Use **prepared statements / parameterized queries** everywhere.
- Prefer an ORM or a small DB helper that enforces parameters.
- **Never** build SQL using string concatenation or f-strings/format.
- Validate inputs for expected formats (length, character set, whitelist where sensible).
- Use **least privilege** DB accounts (no schema changes from the app account).
- Centralize secrets with environment variables / secret manager.
- Monitor for anomalies (unexpected errors, odd characters, repeated failures).
- Keep dependencies patched; add WAF/IDS where appropriate.


## Code Patterns
**Python (sqlite3)**
```python
conn.execute('SELECT * FROM users WHERE username = ?', (username,))