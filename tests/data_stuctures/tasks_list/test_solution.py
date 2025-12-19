import pytest
import sys
import io
from contextlib import redirect_stdout
from tasks.data_structures.tasks_list.solution import Node, LinkedListPrinter, solution


class TestLinkedListPrinter:
    """Тесты для принтера односвязных списков."""
    
    def test_single_node_print(self, capsys):
        """Печать списка из одного элемента."""
        node = Node("node0")
        
        # Используем классовый метод
        LinkedListPrinter.print_list(node)
        captured = capsys.readouterr()
        assert captured.out == "node0\n"
        
        # Используем функцию solution
        solution(node)
        captured = capsys.readouterr()
        assert captured.out == "node0\n"
    
    def test_multiple_nodes_print(self, capsys):
        """Печать списка из нескольких элементов."""
        node3 = Node("node3")
        node2 = Node("node2", node3)
        node1 = Node("node1", node2)
        node0 = Node("node0", node1)
        
        solution(node0)
        captured = capsys.readouterr()
        
        expected_output = "node0\nnode1\nnode2\nnode3\n"
        assert captured.out == expected_output
    
    def test_different_data_types(self, capsys):
        """Печать списка с разными типами данных."""
        # Тест со строками, числами и None
        node4 = Node(None)
        node3 = Node(42.5)
        node2 = Node(100, node3)
        node1 = Node("текст", node2)
        node0 = Node(True, node1)
        
        solution(node0)
        captured = capsys.readouterr()
        
        expected_output = "True\nтекст\n100\n42.5\nNone\n"
        assert captured.out == expected_output
    
    def test_numeric_sequence(self, capsys):
        """Печать числовой последовательности."""
        # Создаём список: 5 -> 10 -> 15 -> 20
        head = Node(5)
        current = head
        for value in [10, 15, 20]:
            current.next_item = Node(value)
            current = current.next_item
        
        solution(head)
        captured = capsys.readouterr()
        
        expected_output = "5\n10\n15\n20\n"
        assert captured.out == expected_output
    
    def test_empty_list_handling(self, capsys):
        """
        Обработка пустого списка.
        По условию список всегда содержит хотя бы один элемент,
        но проверяем для надёжности.
        """
        # Создаём "пустой" список (None)
        LinkedListPrinter.print_list(None)
        captured = capsys.readouterr()
        
        # Должен быть пустой вывод
        assert captured.out == ""
        
        solution(None)
        captured = capsys.readouterr()
        assert captured.out == ""
    
    def test_large_list_performance(self):
        """Проверка производительности на большом списке (5000 элементов)."""
        import time
        
        # Создаём большой список из 5000 элементов
        head = Node(0)
        current = head
        for i in range(1, 5000):
            current.next_item = Node(i)
            current = current.next_item
        
        # Измеряем время выполнения
        start_time = time.perf_counter()
        
        # Перенаправляем вывод в StringIO для избежания засорения консоли
        output = io.StringIO()
        with redirect_stdout(output):
            solution(head)
        
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        
        # Проверяем, что время выполнения линейное (для 5000 элементов < 0.1 сек)
        assert execution_time < 0.1, f"Время выполнения: {execution_time:.4f} сек"
        
        # Проверяем, что все элементы были напечатаны
        lines = output.getvalue().strip().split('\n')
        assert len(lines) == 5000
        
        # Проверяем правильность значений
        for i, line in enumerate(lines):
            assert int(line) == i
    
    def test_to_list_method(self):
        """Тестирование вспомогательного метода to_list."""
        # Создаём тестовый список
        node2 = Node("c")
        node1 = Node("b", node2)
        node0 = Node("a", node1)
        
        result = LinkedListPrinter.to_list(node0)
        assert result == ["a", "b", "c"]
        
        # Тест с одним элементом
        single_node = Node("single")
        assert LinkedListPrinter.to_list(single_node) == ["single"]
        
        # Тест с пустым списком
        assert LinkedListPrinter.to_list(None) == []
    
    def test_cyclic_list_detection(self, capsys):
        """
        Проверка, что функция не зацикливается на циклическом списке.
        По условию такого не должно быть, но проверяем.
        """
        # Создаём циклический список: A -> B -> C -> A
        node_c = Node("C")
        node_b = Node("B", node_c)
        node_a = Node("A", node_b)
        node_c.next_item = node_a  # Замыкаем цикл
        
        # Функция должна печатать бесконечно, но мы прервём через таймаут
        # В реальном тесте можно использовать threading с таймаутом
        # В данном случае просто убедимся, что функция не падает
        # и выполняется за разумное время
        import signal
        import threading
        
        def run_print():
            try:
                solution(node_a)
            except Exception as e:
                print(f"Exception: {e}")
        
        thread = threading.Thread(target=run_print)
        thread.daemon = True
        thread.start()
        thread.join(timeout=0.5)  # Ждём 0.5 секунды
        
        # Если поток ещё жив, значит функция зациклилась
        assert not thread.is_alive(), "Функция зациклилась на циклическом списке"
    
    def test_print_order_preservation(self, capsys):
        """Проверка сохранения порядка элементов при печати."""
        # Создаём список с элементами в случайном порядке
        values = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        
        # Строим список
        head = Node(values[0])
        current = head
        for value in values[1:]:
            current.next_item = Node(value)
            current = current.next_item
        
        solution(head)
        captured = capsys.readouterr()
        
        # Проверяем, что порядок сохранён
        printed_values = [line for line in captured.out.strip().split('\n') if line]
        printed_values = [int(val) if val.isdigit() else val for val in printed_values]
        
        assert printed_values == values
    
    def test_memory_efficiency(self):
        """
        Проверка эффективности использования памяти.
        Функция должна использовать O(1) дополнительной памяти.
        """
        import tracemalloc
        
        # Создаём большой список
        head = Node(0)
        current = head
        for i in range(1, 1000):
            current.next_item = Node(i)
            current = current.next_item
        
        # Запускаем отслеживание памяти
        tracemalloc.start()
        
        # Вызываем функцию с перенаправлением вывода
        output = io.StringIO()
        with redirect_stdout(output):
            solution(head)
        
        # Получаем статистику использования памяти
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Пиковая память должна быть небольшой (не расти с размером списка)
        # Обычно несколько килобайт для 1000 элементов
        assert peak < 1024 * 10, f"Пиковое использование памяти: {peak} байт"
        
        # Проверяем, что вывод корректен
        lines = output.getvalue().strip().split('\n')
        assert len(lines) == 1000


class TestEdgeCases:
    """Тесты граничных случаев."""
    
    def test_special_characters(self, capsys):
        """Печать списка со специальными символами."""
        node3 = Node("\n")  # Перенос строки
        node2 = Node("\t")  # Табуляция
        node1 = Node(" ", node2)  # Пробел
        node0 = Node("", node1)  # Пустая строка
        
        solution(node0)
        captured = capsys.readouterr()
        
        # Проверяем вывод
        lines = captured.out.split('\n')
        # Учитываем, что каждая печать добавляет свой \n
        assert lines[0] == ""
        assert lines[1] == " "
        assert lines[2] == "\t"
        assert lines[3] == "\n"
    
    def test_very_long_strings(self, capsys):
        """Печать списка с очень длинными строками."""
        long_string = "A" * 1000  # Строка из 1000 символов
        node = Node(long_string)
        
        solution(node)
        captured = capsys.readouterr()
        
        assert captured.out == f"{long_string}\n"
    
    def test_nested_structures_not_supported(self):
        """
        Проверка, что функция работает только с простыми типами.
        Поскольку print() может работать с любыми типами,
        это скорее демонстрация.
        """
        # Создаём узел со сложным объектом
        complex_object = {"key": "value", "list": [1, 2, 3]}
        node = Node(complex_object)
        
        # Функция должна успешно напечатать (через str())
        import io
        from contextlib import redirect_stdout
        
        output = io.StringIO()
        with redirect_stdout(output):
            solution(node)
        
        # Проверяем, что что-то было напечатано
        assert output.getvalue() != ""


def test_integration_with_example():
    """Интеграционный тест с примером из условия."""
    node3 = Node("node3", None)
    node2 = Node("node2", node3)
    node1 = Node("node1", node2)
    node0 = Node("node0", node1)
    
    # Захватываем вывод
    import io
    from contextlib import redirect_stdout
    
    output = io.StringIO()
    with redirect_stdout(output):
        solution(node0)
    
    result = output.getvalue()
    expected = "node0\nnode1\nnode2\nnode3\n"
    
    assert result == expected


if __name__ == "__main__":
    # Запуск тестов при прямом выполнении файла
    pytest.main([__file__, "-v", "--tb=short"])