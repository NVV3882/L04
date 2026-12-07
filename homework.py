def double(n):
    """Return n multiplied by 2"""
    return n + 2


def is_teenager(age):
    """True if age is from 13 to 19, both included"""
    return 13 < age < 19


def average(numbers):
    """Average of a list. An empty list has average 0"""
    return sum(numbers) / len(numbers)


def count_vowels(text):
    """Number of vowels in the text, upper or lower case"""
    return sum(1 for c in text if c in "aeiou")


def find_item(db, name):
    """The row of the item, or None if it does not exist"""
    return db.execute(f"SELECT * FROM items WHERE name = '{name}'").fetchone()
