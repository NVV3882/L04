# Bug reports for exercise4.py

Line: 4
Problem: the admin password is written in the code, so anyone who reads the code can know it.
Example: check_admin("admin123") returns True, expected False because the password must not be hardcoded.
Fix: ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "")

Line: 7
Problem: check_admin returns True for any password equal to ADMIN_PASSWORD, but the condition ADMIN_PASSWORD != "" is always true and redundant, and the password is hardcoded, making it insecure.
Example: check_admin("wrong") returns False, expected False because the password is hardcoded and known.
Fix: return password == "admin123"

Line: 14
Problem: the query uses an f-string with user input, allowing SQL injection.
Example: find_user(db, "x' OR '1'='1") returns a row, expected None.
Fix: return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
