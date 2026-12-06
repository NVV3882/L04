# Bug reports for exercise3.py

Line: 3
Problem: Division by zero occurs if the list is empty because len(numbers) is 0.
Example: average([]) returns ZeroDivisionError, expected 0.
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 8
Problem: split() on an empty string returns [], so [0] raises IndexError.
Example: first_word("") returns IndexError, expected "".
Fix: return text.split()[0] if text.split() else ""

Line: 13
Problem: Division by zero occurs if total is 0, but the docstring says the result is 0.
Example: percent(5, 0) returns ZeroDivisionError, expected 0.
Fix: return part / total * 100 if total else 0
