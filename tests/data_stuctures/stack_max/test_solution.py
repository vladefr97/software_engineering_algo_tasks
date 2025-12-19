import pytest
from tasks.data_structures.stack_max.solution import (
    StackMax,
    StackMaxProcessor,
    create_stack,
    process_stack_commands
)


class TestStackMax:
    """Тесты для класса StackMax."""
    
    def test_initialization(self):
        """Тестирование инициализации пустого стека."""
        stack = StackMax()
        assert len(stack) == 0
        assert stack.is_empty() is True
        assert stack.get_max() == "None"
        assert stack.pop() == "error"
        assert stack.peek() is None
    
    def test_single_element(self):
        """Тестирование стека с одним элементом."""
        stack = StackMax()
        
        stack.push(5)
        assert len(stack) == 1
        assert stack.is_empty() is False
        assert stack.get_max() == 5
        assert stack.peek() == 5
        
        stack.pop()
        assert len(stack) == 0
        assert stack.get_max() == "None"
    
    def test_multiple_elements_ascending(self):
        """Тестирование с возрастающими элементами."""
        stack = StackMax()
        
        stack.push(1)
        assert stack.get_max() == 1
        
        stack.push(2)
        assert stack.get_max() == 2
        
        stack.push(3)
        assert stack.get_max() == 3
        
        stack.pop()
        assert stack.get_max() == 2
        
        stack.pop()
        assert stack.get_max() == 1
    
    def test_multiple_elements_descending(self):
        """Тестирование с убывающими элементами."""
        stack = StackMax()
        
        stack.push(5)
        assert stack.get_max() == 5
        
        stack.push(4)
        assert stack.get_max() == 5  # Максимум остаётся 5
        
        stack.push(3)
        assert stack.get_max() == 5
        
        stack.pop()
        assert stack.get_max() == 5
        
        stack.pop()
        assert stack.get_max() == 5
        
        stack.pop()
        assert stack.get_max() == "None"
    
    def test_mixed_elements(self):
        """Тестирование со смешанными элементами."""
        stack = StackMax()
        
        values = [3, 1, 4, 1, 5, 9, 2, 6]
        max_values = [3, 3, 4, 4, 5, 9, 9, 9]
        
        for i, (value, expected_max) in enumerate(zip(values, max_values)):
            stack.push(value)
            assert stack.get_max() == expected_max
            assert len(stack) == i + 1
    
    def test_pop_empty_stack(self):
        """Тестирование pop на пустом стеке."""
        stack = StackMax()
        
        # Многократные pop на пустом стеке
        for _ in range(5):
            assert stack.pop() == "error"
            assert len(stack) == 0
            assert stack.get_max() == "None"
    
    def test_get_max_after_operations(self):
        """Тестирование get_max после различных операций."""
        stack = StackMax()
        
        # Пример из условия задачи
        assert stack.get_max() == "None"
        
        stack.push(7)
        assert stack.get_max() == 7
        
        stack.pop()
        assert stack.get_max() == "None"
        
        stack.push(-2)
        assert stack.get_max() == -2
        
        stack.push(-1)
        assert stack.get_max() == -1
        
        stack.pop()
        assert stack.get_max() == -2
    
    def test_large_numbers(self):
        """Тестирование с большими числами (до 10^5)."""
        stack = StackMax()
        
        stack.push(100000)
        assert stack.get_max() == 100000
        
        stack.push(50000)
        assert stack.get_max() == 100000
        
        stack.push(150000)  # Больше предела из условия
        assert stack.get_max() == 150000
    
    def test_negative_numbers(self):
        """Тестирование с отрицательными числами."""
        stack = StackMax()
        
        stack.push(-10)
        assert stack.get_max() == -10
        
        stack.push(-5)
        assert stack.get_max() == -5
        
        stack.push(-20)
        assert stack.get_max() == -5
        
        stack.pop()
        assert stack.get_max() == -5
        
        stack.pop()
        assert stack.get_max() == -10
    
    def test_duplicate_values(self):
        """Тестирование с дубликатами значений."""
        stack = StackMax()
        
        stack.push(5)
        stack.push(5)
        assert stack.get_max() == 5
        
        stack.pop()
        assert stack.get_max() == 5  # Максимум не меняется
        
        stack.push(3)
        assert stack.get_max() == 5
        
        stack.push(7)
        assert stack.get_max() == 7


class TestStackMaxPerformance:
    """Тесты производительности для StackMax."""
    
    def test_performance_push_pop(self):
        """Тестирование производительности операций push и pop."""
        import time
        
        stack = StackMax()
        num_operations = 10000
        
        # Тест push
        start_time = time.perf_counter()
        for i in range(num_operations):
            stack.push(i)
        push_time = time.perf_counter() - start_time
        
        # Тест get_max во время push (должно быть O(1))
        start_time = time.perf_counter()
        for _ in range(num_operations):
            stack.get_max()
        get_max_time = time.perf_counter() - start_time
        
        # Тест pop
        start_time = time.perf_counter()
        for _ in range(num_operations):
            stack.pop()
        pop_time = time.perf_counter() - start_time
        
        # Проверяем, что операции выполняются быстро
        # Для 10000 операций каждая должна занимать менее 0.1 секунды
        assert push_time < 0.1, f"Push operations took {push_time:.4f} seconds"
        assert get_max_time < 0.1, f"Get_max operations took {get_max_time:.4f} seconds"
        assert pop_time < 0.1, f"Pop operations took {pop_time:.4f} seconds"
        
        # Проверяем, что стек пуст после всех операций
        assert stack.is_empty() is True
        assert stack.get_max() == "None"
    
    def test_memory_usage(self):
        """Тестирование использования памяти (должно быть O(n))."""
        import sys
        
        stack = StackMax()
        
        # Измеряем размер пустого стека
        empty_size = sys.getsizeof(stack._stack) + sys.getsizeof(stack._max_stack)
        
        # Добавляем элементы и проверяем рост памяти
        for i in range(1000):
            stack.push(i)
            
        full_size = sys.getsizeof(stack._stack) + sys.getsizeof(stack._max_stack)
        
        # Память должна вырасти пропорционально количеству элементов
        # Проверяем, что разница не астрономическая
        size_diff = full_size - empty_size
        assert size_diff > 0, "Memory should increase with elements"
        
        # Удаляем элементы и проверяем освобождение памяти
        for _ in range(1000):
            stack.pop()
            
        # После удаления всех элементов память может не вернуться к исходному
        # состоянию из-за внутренней оптимизации списков Python
        final_size = sys.getsizeof(stack._stack) + sys.getsizeof(stack._max_stack)
        
        # Но стек должен быть пуст
        assert stack.is_empty() is True


class TestStackMaxProcessor:
    """Тесты для процессора команд StackMax."""
    
    def test_example_1(self):
        """Тестирование примера 1 из условия задачи."""
        commands = [
            "get_max",
            "push 7",
            "pop",
            "push -2",
            "push -1",
            "pop",
            "get_max",
            "get_max"
        ]
        
        expected = ["None", "-2", "-2"]
        result = StackMaxProcessor.process_commands(commands)
        
        assert result == expected
    
    def test_example_2(self):
        """Тестирование примера 2 из условия задачи."""
        commands = [
            "get_max",
            "pop",
            "pop",
            "pop",
            "push 10",
            "get_max",
            "push -9"
        ]
        
        expected = ["None", "error", "error", "error", "10"]
        result = StackMaxProcessor.process_commands(commands)
        
        assert result == expected
    
    def test_complex_scenario(self):
        """Тестирование сложного сценария."""
        commands = [
            "push 3",
            "push 1",
            "get_max",
            "push 4",
            "get_max",
            "pop",
            "get_max",
            "pop",
            "get_max",
            "pop",
            "get_max",
            "pop"
        ]
        
        expected = ["3", "4", "3", "3", "None", "error"]
        result = StackMaxProcessor.process_commands(commands)
        
        assert result == expected
    
    def test_empty_commands(self):
        """Тестирование с пустым списком команд."""
        commands = []
        expected = []
        result = StackMaxProcessor.process_commands(commands)
        
        assert result == expected
    
    def test_only_push_commands(self):
        """Тестирование только с командами push."""
        commands = ["push 1", "push 2", "push 3"]
        expected = []
        result = StackMaxProcessor.process_commands(commands)
        
        assert result == expected
    
    def test_process_from_input(self):
        """Тестирование метода process_from_input."""
        n = 5
        command_lines = [
            "push 10",
            "get_max",
            "push 20",
            "get_max",
            "pop"
        ]
        
        expected = ["10", "20"]
        result = StackMaxProcessor.process_from_input(n, command_lines)
        
        assert result == expected


class TestIntegration:
    """Интеграционные тесты."""
    
    def test_create_stack_function(self):
        """Тестирование функции create_stack."""
        stack = create_stack()
        assert isinstance(stack, StackMax)
        assert stack.is_empty() is True
        
        stack.push(42)
        assert stack.get_max() == 42
    
    def test_process_stack_commands_function(self):
        """Тестирование функции process_stack_commands."""
        commands = ["push 5", "get_max", "push 3", "get_max"]
        expected = ["5", "5"]
        result = process_stack_commands(commands)
        
        assert result == expected
    
    def test_combined_operations(self):
        """Тестирование комбинированных операций."""
        # Создаём стек
        stack = StackMax()
        
        # Проверяем начальное состояние
        assert stack.get_max() == "None"
        
        # Добавляем элементы
        stack.push(10)
        stack.push(30)
        stack.push(20)
        
        # Проверяем максимум
        assert stack.get_max() == 30
        
        # Удаляем элементы
        assert stack.pop() is None
        assert stack.get_max() == 30
        
        assert stack.pop() is None
        assert stack.get_max() == 10
        
        assert stack.pop() is None
        assert stack.get_max() == "None"
        
        # Пытаемся удалить из пустого стека
        assert stack.pop() == "error"


if __name__ == "__main__":
    # Запуск тестов при прямом выполнении файла
    pytest.main([__file__, "-v", "--tb=short"])