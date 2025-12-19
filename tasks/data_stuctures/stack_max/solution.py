class StackMax:
    """
    Стек с поддержкой операции получения максимального элемента.
    
    Реализует операции:
    - push(x): добавление элемента в стек
    - pop(): удаление элемента с вершины стека
    - get_max(): получение максимального элемента в стеке
    
    Все операции выполняются за O(1) времени.
    """
    
    def __init__(self) -> None:
        """Инициализирует пустой стек."""
        self._stack: list[int] = []  # Основной стек для хранения элементов
        self._max_stack: list[int] = []  # Вспомогательный стек для хранения максимумов
        
    def __len__(self) -> int:
        """Возвращает количество элементов в стеке."""
        return len(self._stack)
    
    def is_empty(self) -> bool:
        """Проверяет, пуст ли стек."""
        return len(self._stack) == 0
    
    def push(self, x: int) -> None:
        """
        Добавляет целое число x в стек.
        
        Args:
            x: Целое число для добавления
            
        Time Complexity: O(1)
        """
        # Добавляем элемент в основной стек
        self._stack.append(x)
        
        # Обновляем стек максимумов
        if not self._max_stack:
            # Если стек максимумов пуст, текущий элемент - максимум
            self._max_stack.append(x)
        else:
            # Иначе максимум - больший из текущего элемента и предыдущего максимума
            current_max = self._max_stack[-1]
            self._max_stack.append(max(x, current_max))
    
    def pop(self) -> None | str:
        """
        Удаляет число с вершины стека.
        
        Returns:
            None если операция успешна, иначе строка "error"
            
        Time Complexity: O(1)
        
        Raises:
            Неявно возвращает "error" при попытке удаления из пустого стека
        """
        if self.is_empty():
            return "error"
            
        # Удаляем элемент из обоих стеков
        self._stack.pop()
        self._max_stack.pop()
        
        return None
    
    def get_max(self) -> int | str:
        """
        Возвращает максимальное число в стеке.
        
        Returns:
            Максимальное число в стеке или "None" если стек пуст
            
        Time Complexity: O(1)
        """
        if self.is_empty():
            return "None"
            
        return self._max_stack[-1]
    
    def peek(self) -> int | None:
        """
        Возвращает элемент на вершине стека без его удаления.
        
        Returns:
            Элемент на вершине стека или None если стек пуст
        """
        if self.is_empty():
            return None
            
        return self._stack[-1]


class StackMaxProcessor:
    """
    Обработчик команд для StackMax.
    
    Обрабатывает входные команды и формирует вывод согласно формату задачи.
    """
    
    @staticmethod
    def process_commands(commands: list[str]) -> list[str]:
        """
        Обрабатывает список команд и возвращает результат.
        
        Args:
            commands: Список команд в текстовом формате
            
        Returns:
            Список строк с результатами выполнения команд
            
        Example:
            >>> commands = ["get_max", "push 7", "pop", "push -2"]
            >>> StackMaxProcessor.process_commands(commands)
            ['None']
        """
        stack = StackMax()
        results: list[str] = []
        
        for command in commands:
            if command.startswith("push"):
                # Извлекаем число из команды push
                _, value_str = command.split()
                value = int(value_str)
                stack.push(value)
                
            elif command == "pop":
                result = stack.pop()
                if result is not None:  # Вернулась строка "error"
                    results.append(result)
                    
            elif command == "get_max":
                result = stack.get_max()
                # Преобразуем результат в строку (числа тоже)
                results.append(str(result))
                
        return results
    
    @staticmethod
    def process_from_input(n: int, command_lines: list[str]) -> list[str]:
        """
        Обрабатывает команды в формате ввода задачи.
        
        Args:
            n: Количество команд
            command_lines: Список из n строк с командами
            
        Returns:
            Список строк для вывода
        """
        return StackMaxProcessor.process_commands(command_lines)


# Функции для удобного использования
def create_stack() -> StackMax:
    """Создаёт и возвращает новый экземпляр StackMax."""
    return StackMax()


def process_stack_commands(commands: list[str]) -> list[str]:
    """Обрабатывает команды для стека и возвращает результаты."""
    return StackMaxProcessor.process_commands(commands)