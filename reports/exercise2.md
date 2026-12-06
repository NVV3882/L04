# Bug reports for exercise2.py

Line: 3
Problem: is_passing returns False for grade 5, but the docstring says 5 or more.
Example: is_passing(5) returns False, expected True.
Fix: return grade >= 5

Line: 13
Problem: clamp incorrectly uses min(x, low) and max(low, min(x, low)), which results in x being clamped to low regardless of high.
Example: clamp(10, 5, 15) returns 5, expected 10.
Fix: return max(low, min(x, high))

Line: 6
Problem: is_valid_password leaks password in the code, violating security best practices.
Example: is_valid_password("secret123") processes "secret123" in plain text, which is unsafe.
Fix: remove or obfuscate password input; do not store or process passwords in code.
