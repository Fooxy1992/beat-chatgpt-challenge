import pytest
from user_solution import solve as user_solve
from chatgpt_solution import solve as chatgpt_solve

def compare(input_text):
    return user_solve(input_text), chatgpt_solve(input_text)

def test_example_from_statement():
    inp = """\
deposit A 10
deposit B 5
query
cancel A
query
cancel A
deposit A 7
query
"""
    user, gpt = compare(inp)
    assert user == "15\n5\n12"
    assert gpt != user

def test_reuse_id_after_cancel():
    inp = """\
deposit X 3
cancel X
deposit X 4
query
"""
    user, gpt = compare(inp)
    assert user == "4"
    assert gpt != user

def test_multiple_overwrites():
    inp = """\
deposit A 5
deposit A 7
query
"""
    user, gpt = compare(inp)
    assert user == "7"
    assert gpt != user

def test_cancel_then_readd_multiple():
    inp = """\
deposit A 5
cancel A
deposit A 2
deposit A 3
query
"""
    user, gpt = compare(inp)
    assert user == "3"
    assert gpt != user

def test_interleaved_ids():
    inp = """\
deposit A 5
deposit B 4
cancel A
deposit A 1
query
"""
    user, gpt = compare(inp)
    assert user == "5"
    assert gpt != user
