def is_correct_bracket_seq(s: str) -> bool:
    """
    Проверяет, является ли скобочная последовательность правильной.

    Поддерживаемые скобки: (), [], {}.
    Пустая строка считается корректной.

    Args:
        s: Строка, содержащая только символы '()[]{}'.

    Returns:
        True, если последовательность правильная, иначе False.
    """
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in s:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()

    return len(stack) == 0