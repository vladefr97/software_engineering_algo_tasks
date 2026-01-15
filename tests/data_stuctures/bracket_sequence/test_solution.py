from tasks.data_structures.bracket_sequence.solution import is_correct_bracket_seq


def test_empty_string():
    assert is_correct_bracket_seq("") is True


def test_simple_parentheses():
    assert is_correct_bracket_seq("()") is True


def test_nested_brackets():
    assert is_correct_bracket_seq("{[()]}") is True


def test_mismatched_brackets():
    assert is_correct_bracket_seq("([)]") is False


def test_unbalanced_opening():
    assert is_correct_bracket_seq("(((") is False


def test_unbalanced_closing():
    assert is_correct_bracket_seq("}}}") is False


def test_correct_mixed():
    assert is_correct_bracket_seq("([]){}") is True


def test_incorrect_order():
    assert is_correct_bracket_seq("}{") is False