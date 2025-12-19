import pytest
from tasks.data_structures.bracket_sequence.solution import (
    is_correct_bracket_seq,
    BracketValidator
)


class TestBracketValidator:
    """Тесты валидатора скобочных последовательностей."""
    
    def test_empty_string_is_valid(self):
        """Пустая строка должна считаться правильной последовательностью."""
        assert is_correct_bracket_seq("") is True
        assert BracketValidator.is_correct_bracket_seq("") is True
    
    def test_simple_correct_sequences(self):
        """Простые правильные последовательности."""
        test_cases = [
            "()",
            "[]",
            "{}",
            "()[]{}",
            "([])",
            "{()}",
            "[{}]",
        ]
        
        for sequence in test_cases:
            assert is_correct_bracket_seq(sequence) is True, \
                f"Последовательность '{sequence}' должна быть правильной"
    
    def test_complex_correct_sequences(self):
        """Сложные вложенные правильные последовательности."""
        test_cases = [
            "{[()]}",
            "({[]})",
            "{[()()]}",
            "((([])))",
            "{{{[[[((()))]]]}}}",
        ]
        
        for sequence in test_cases:
            assert is_correct_bracket_seq(sequence) is True, \
                f"Последовательность '{sequence}' должна быть правильной"
    
    def test_incorrect_sequences(self):
        """Неправильные последовательности."""
        test_cases = [
            ("(", False),  # Только открывающая
            (")", False),  # Только закрывающая
            ("([)]", False),  # Неправильный порядок
            ("{[}]", False),  # Несоответствие типов
            ("({)}", False),  # Пересечение скобок
            ("(((", False),  # Не закрытые
            ("}}}", False),  # Лишние закрывающие
            ("({[)", False),  # Непарные
        ]
        
        for sequence, expected in test_cases:
            assert is_correct_bracket_seq(sequence) is expected, \
                f"Последовательность '{sequence}' должна быть {'правильной' if expected else 'неправильной'}"
    
    def test_mixed_bracket_types(self):
        """Смешанные типы скобок в правильном порядке."""
        assert is_correct_bracket_seq("()[]{}") is True
        assert is_correct_bracket_seq("([{}])") is True
        assert is_correct_bracket_seq("{[()]}") is True
    
    def test_class_method_and_function_equivalence(self):
        """Проверка эквивалентности вызова через класс и функцию."""
        test_sequences = ["", "()", "([)]", "{[()]}", "((("]
        
        for sequence in test_sequences:
            class_result = BracketValidator.is_correct_bracket_seq(sequence)
            func_result = is_correct_bracket_seq(sequence)
            assert class_result == func_result, \
                f"Результаты должны совпадать для '{sequence}'"
    
    def test_performance_large_sequence(self):
        """Проверка производительности на большой последовательности."""
        # Создаём большую правильную последовательность
        large_correct = "(" * 10000 + ")" * 10000
        
        # Должно работать быстро (O(n))
        assert is_correct_bracket_seq(large_correct) is True
        
        # Неправильная большая последовательность
        large_incorrect = "(" * 10000 + "]" * 10000
        assert is_correct_bracket_seq(large_incorrect) is False
    
    def test_memory_usage(self):
        """Проверка использования памяти (не должен расти экспоненциально)."""
        # Последовательность с глубокой вложенностью
        depth = 1000
        nested = "(" * depth + ")" * depth
        
        # Если реализация использует рекурсию, это вызовет RecursionError
        # Наша реализация использует стек, поэтому должна работать
        assert is_correct_bracket_seq(nested) is True


if __name__ == "__main__":
    # Запуск тестов при прямом выполнении файла
    pytest.main([__file__, "-v"])