import os
import sqlite3
import subprocess

import pytest

import homework
from homework import *


# bug report 1
def test_r1_double_returns_n_multiplied_by_2():
    assert double(3) == 6


# bug report 2
def test_r2_is_teenager():
    assert is_teenager(13) == True
    assert is_teenager(19) == True


# bug report 3
def test_r3_average_empty_list():
    assert average([]) == 0


# bug report 4
def test_r4_find_item_sql_injection():
    import sqlite3
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE items (name TEXT)")
    db.execute("INSERT INTO items VALUES ('pen')")
    assert find_item(db, "x' OR '1'='1") is None
