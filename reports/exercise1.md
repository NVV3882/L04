# Bug reports for exercise1.py

Line: 3
Problem: The function is_even returns True for odd numbers because it checks if n % 2 == 1, which is incorrect for even numbers.
Example: is_even(4) returns False, expected True.
Fix: return n % 2 == 0

Line: 8
Problem: The function rectangle_area returns the sum of width and height, not the product as described in the docstring.
Example: rectangle_area(3, 4) returns 7, expected 12.
Fix: return width * height

Line: 13
Problem: The function double adds 2 to n, but the docstring says "twice the number n", which means multiplication by 2.
Example: double(5) returns 7, expected 10.
Fix: return n * 2
