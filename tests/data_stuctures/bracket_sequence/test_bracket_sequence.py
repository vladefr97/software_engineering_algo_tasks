from tasks.data_structures.bracket_sequence import is_correct_bracket_seq

def test_empty():
    assert is_correct_bracket_seq("") is True

def test_simple():
    assert is_correct_bracket_seq("()") is True

def test_nested():
    assert is_correct_bracket_seq("{[()]}") is True

def test_wrong_order():
    assert is_correct_bracket_seq("([)]") is False

def test_unbalanced():
    assert is_correct_bracket_seq("(((") is False