class BracketValidator:
    """Валидатор скобочных последовательностей."""
    
    # Соответствие открывающих и закрывающих скобок
    BRACKET_PAIRS = {'(': ')', '[': ']', '{': '}'}
    
    @classmethod
    def is_correct_bracket_seq(cls, sequence: str) -> bool:
        """
        Проверяет, является ли скобочная последовательность правильной.
        
        Args:
            sequence: Строка, содержащая только символы скобок ()[]{}
            
        Returns:
            True если последовательность правильная, иначе False
            
        Examples:
            >>> BracketValidator.is_correct_bracket_seq("{[()]}")
            True
            >>> BracketValidator.is_correct_bracket_seq("([)]")
            False
        """
        # Пустая строка считается правильной
        if not sequence:
            return True
            
        stack = []
        
        for bracket in sequence:
            if bracket in cls.BRACKET_PAIRS:  # Открывающая скобка
                stack.append(bracket)
            else:  # Закрывающая скобка
                # Если стек пуст или скобки не соответствуют
                if not stack or cls.BRACKET_PAIRS[stack.pop()] != bracket:
                    return False
                    
        # Последовательность правильна, если стек пуст
        return len(stack) == 0


# Функция для прямого вызова (сохраняем требуемый интерфейс)
def is_correct_bracket_seq(sequence: str) -> bool:
    """
    Проверяет правильность скобочной последовательности.
    
    Args:
        sequence: Строка со скобочной последовательностью
        
    Returns:
        True если последовательность правильная, иначе False
    """
    return BracketValidator.is_correct_bracket_seq(sequence)