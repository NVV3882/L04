# Bug reports for homework.py

Line: 3
Problem: double returns n + 2, but the docstring says n multiplied by 2.
Example: double(3) returns 5, expected 6.
Fix: return n * 2

Line: 8
Problem: is_teenager returns False for age 13 and 19, but the docstring says 13 to 19 inclusive.
Example: is_teenager(13) returns False, expected True; is_teenager(19) returns False, expected True.
Fix: return 13 <= age <= 19

Line: 13
Problem: average crashes on an empty list because len(numbers) is 0, causing division by zero.
Example: average([]) returns ZeroDivisionError, expected 0.
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 23
Problem: the query uses an f-string, so a user can inject SQL.
Example: find_item(db, "x' OR '1'='1") returns the first row, expected None.
Fix: return db.execute("SELECT * FROM items WHERE name = ?", (name,)).fetchone()
