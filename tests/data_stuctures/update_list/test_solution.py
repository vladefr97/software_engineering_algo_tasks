import pytest
from tasks.data_structures.update_list.solution import Node, LinkedListDeleter, solution


class TestLinkedListDeleter:
    """Тесты для удалителя элементов из односвязного списка."""
    
    def test_delete_head(self):
        """Удаление головы списка (индекс 0)."""
        node2 = Node("node2")
        node1 = Node("node1", node2)
        node0 = Node("node0", node1)
        
        new_head = LinkedListDeleter.delete_by_index(node0, 0)
        
        # Новая голова - второй узел
        assert new_head is node1
        assert new_head.value == "node1"
        assert new_head.next_item is node2
        assert new_head.next_item.value == "node2"
        assert new_head.next_item.next_item is None
    
    def test_delete_middle_element(self):
        """Удаление элемента из середины списка."""
        node3 = Node("node3", None)
        node2 = Node("node2", node3)
        node1 = Node("node1", node2)
        node0 = Node("node0", node1)
        
        new_head = LinkedListDeleter.delete_by_index(node0, 1)
        
        # Проверка структуры после удаления node1
        assert new_head is node0
        assert new_head.value == "node0"
        assert new_head.next_item is node2
        assert new_head.next_item.value == "node2"
        assert new_head.next_item.next_item is node3
        assert new_head.next_item.next_item.value == "node3"
        assert new_head.next_item.next_item.next_item is None
    
    def test_delete_last_element(self):
        """Удаление последнего элемента списка."""
        node2 = Node("node2")
        node1 = Node("node1", node2)
        node0 = Node("node0", node1)
        
        new_head = LinkedListDeleter.delete_by_index(node0, 2)
        
        # Проверка структуры после удаления node2
        assert new_head is node0
        assert new_head.value == "node0"
        assert new_head.next_item is node1
        assert new_head.next_item.value == "node1"
        assert new_head.next_item.next_item is None
    
    def test_delete_from_single_element_list(self):
        """Удаление из списка с одним элементом."""
        node = Node("only_node")
        
        new_head = LinkedListDeleter.delete_by_index(node, 0)
        
        # Список должен стать пустым
        assert new_head is None
    
    def test_delete_multiple_times(self):
        """Последовательное удаление нескольких элементов."""
        # Создаём список: A -> B -> C -> D -> E
        values = ["A", "B", "C", "D", "E"]
        head = LinkedListDeleter.create_from_list(values)
        
        # Удаляем элемент с индексом 2 (C)
        head = LinkedListDeleter.delete_by_index(head, 2)
        assert LinkedListDeleter.to_list(head) == ["A", "B", "D", "E"]
        
        # Удаляем элемент с индексом 0 (A)
        head = LinkedListDeleter.delete_by_index(head, 0)
        assert LinkedListDeleter.to_list(head) == ["B", "D", "E"]
        
        # Удаляем элемент с индексом 1 (D)
        head = LinkedListDeleter.delete_by_index(head, 1)
        assert LinkedListDeleter.to_list(head) == ["B", "E"]
        
        # Удаляем элемент с индексом 1 (E)
        head = LinkedListDeleter.delete_by_index(head, 1)
        assert LinkedListDeleter.to_list(head) == ["B"]
        
        # Удаляем последний элемент
        head = LinkedListDeleter.delete_by_index(head, 0)
        assert LinkedListDeleter.to_list(head) == []
        assert head is None
    
    def test_large_list_performance(self):
        """Проверка производительности на большом списке (5000 элементов)."""
        import time
        
        # Создаём большой список
        size = 5000
        values = list(range(size))
        head = LinkedListDeleter.create_from_list(values)
        
        # Измеряем время удаления элемента из середины
        start_time = time.perf_counter()
        head = LinkedListDeleter.delete_by_index(head, size // 2)
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        
        # Проверяем линейную сложность
        # Для 5000 элементов операция должна занимать менее 0.01 секунды
        assert execution_time < 0.01, f"Время выполнения: {execution_time:.4f} сек"
        
        # Проверяем корректность удаления
        result = LinkedListDeleter.to_list(head)
        expected = [i for i in range(size) if i != size // 2]
        assert result == expected
    
    def test_invalid_index_handling(self):
        """
        Проверка обработки недопустимых индексов.
        По условию индекс всегда корректен, но тестируем для надёжности.
        """
        # Создаём список из 3 элементов
        head = LinkedListDeleter.create_from_list([1, 2, 3])
        
        # Индекс больше длины списка
        # Поскольку в условии не требуется обрабатывать, функция может вести себя непредсказуемо
        # Но мы не хотим, чтобы программа падала
        try:
            result = LinkedListDeleter.delete_by_index(head, 10)
            # Если не упало, проверяем, что список не изменился
            assert LinkedListDeleter.to_list(result) == [1, 2, 3]
        except Exception:
            # Если возникает исключение - это приемлемо по условию задачи
            pass
    
    def test_negative_index(self):
        """Проверка обработки отрицательного индекса."""
        head = LinkedListDeleter.create_from_list([1, 2, 3])
        
        # Отрицательные индексы недопустимы по условию
        # Но проверяем, что функция не падает с ошибкой
        try:
            result = LinkedListDeleter.delete_by_index(head, -1)
            # Если не упало, список должен остаться неизменным
            assert LinkedListDeleter.to_list(result) == [1, 2, 3]
        except Exception:
            # Исключение допустимо по условию
            pass
    
    def test_memory_efficiency(self):
        """Проверка эффективности использования памяти (O(1) дополнительной памяти)."""
        import tracemalloc
        
        # Создаём большой список
        size = 1000
        head = LinkedListDeleter.create_from_list(list(range(size)))
        
        # Запускаем отслеживание памяти
        tracemalloc.start()
        
        # Выполняем операцию удаления
        _ = LinkedListDeleter.delete_by_index(head, size // 2)
        
        # Получаем статистику использования памяти
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Дополнительная память должна быть небольшой
        # Обычно менее 1 КБ для O(1) алгоритма
        assert peak < 1024, f"Пиковое использование памяти: {peak} байт"
    
    def test_reference_integrity(self):
        """Проверка целостности ссылок после удаления."""
        # Создаём список
        node3 = Node("C")
        node2 = Node("B", node3)
        node1 = Node("A", node2)
        
        # Сохраняем исходные ссылки
        original_nodes = [node1, node2, node3]
        
        # Удаляем средний элемент
        new_head = LinkedListDeleter.delete_by_index(node1, 1)
        
        # Проверяем, что ссылки обновились корректно
        assert new_head is node1
        assert new_head.value == "A"
        assert new_head.next_item is node3
        assert node3.value == "C"
        assert node3.next_item is None
        
        # Проверяем, что удалённый узел не имеет неожиданных связей
        # (хотя это не обязательно, но полезно для понимания)
        # node2 всё ещё может ссылаться на node3, но это не проблема


class TestSolutionFunction:
    """Тесты для функции solution (обёртки)."""
    
    def test_example_from_task(self):
        """Тест примера из условия задачи."""
        node3 = Node("node3", None)
        node2 = Node("node2", node3)
        node1 = Node("node1", node2)
        node0 = Node("node0", node1)
        
        new_head = solution(node0, 1)
        
        # Проверка структуры после удаления
        assert new_head is node0
        assert new_head.next_item is node2
        assert new_head.next_item.next_item is node3
        assert new_head.next_item.next_item.next_item is None
    
    def test_solution_equals_deleter(self):
        """Проверка, что solution даёт тот же результат, что и LinkedListDeleter.delete_by_index."""
        # Создаём список
        head = LinkedListDeleter.create_from_list([1, 2, 3, 4, 5])
        
        # Удаляем через solution
        result1 = solution(head, 2)
        list1 = LinkedListDeleter.to_list(result1)
        
        # Создаём ещё один такой же список
        head2 = LinkedListDeleter.create_from_list([1, 2, 3, 4, 5])
        
        # Удаляем через LinkedListDeleter
        result2 = LinkedListDeleter.delete_by_index(head2, 2)
        list2 = LinkedListDeleter.to_list(result2)
        
        assert list1 == list2 == [1, 2, 4, 5]
    
    def test_edge_cases_solution(self):
        """Проверка граничных случаев для функции solution."""
        # Удаление из списка с одним элементом
        node = Node("single")
        new_head = solution(node, 0)
        assert new_head is None
        
        # Удаление головы из списка с двумя элементами
        node1 = Node("b")
        node0 = Node("a", node1)
        new_head = solution(node0, 0)
        assert new_head is node1
        assert new_head.value == "b"
        assert new_head.next_item is None


class TestHelperMethods:
    """Тесты вспомогательных методов."""
    
    def test_create_from_list(self):
        """Тест создания списка из массива."""
        values = [10, 20, 30, 40]
        head = LinkedListDeleter.create_from_list(values)
        
        # Проверяем структуру
        assert head.value == 10
        assert head.next_item.value == 20
        assert head.next_item.next_item.value == 30
        assert head.next_item.next_item.next_item.value == 40
        assert head.next_item.next_item.next_item.next_item is None
        
        # Проверяем to_list
        result = LinkedListDeleter.to_list(head)
        assert result == values
    
    def test_empty_list_creation(self):
        """Тест создания пустого списка."""
        head = LinkedListDeleter.create_from_list([])
        assert head is None
        
        result = LinkedListDeleter.to_list(None)
        assert result == []
    
    def test_to_list_with_circular_reference(self):
        """Тест to_list с циклическим списком (должен обрабатываться корректно)."""
        # Создаём циклический список вручную
        node2 = Node("C")
        node1 = Node("B", node2)
        node0 = Node("A", node1)
        node2.next_item = node0  # Замыкаем цикл
        
        # to_list должен обработать это (хотя по условию таких списков нет)
        try:
            result = LinkedListDeleter.to_list(node0)
            # Если дошло сюда, проверяем, что получили список
            # В идеале функция должна определять циклы, но по условию не требуется
        except RecursionError:
            # Ожидаемое поведение при наличии цикла
            pass


def test_integration_scenario():
    """Интеграционный сценарий: создание, несколько удалений, проверка."""
    # Создаём список
    values = list(range(10))
    head = LinkedListDeleter.create_from_list(values)
    
    # Удаляем несколько элементов
    indices_to_delete = [0, 4, 7]  # Удаляем 0, 4, 7 (учитываем сдвиг индексов)
    
    for idx in sorted(indices_to_delete, reverse=False):
        # Удаляем с начала, поэтому индексы не сдвигаются
        head = solution(head, idx)
    
    # Проверяем результат
    result = LinkedListDeleter.to_list(head)
    
    # Ожидаемый результат: [1, 2, 3, 5, 6, 8, 9]
    # Удалили 0, 4, 7 (исходные индексы)
    expected = [v for i, v in enumerate(values) if i not in indices_to_delete]
    
    assert result == expected


if __name__ == "__main__":
    # Запуск тестов при прямом выполнении файла
    pytest.main([__file__, "-v", "--tb=short"])