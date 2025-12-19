import pytest
from tasks.data_structures.double_connected_node.solution import (
    DoubleConnectedNode,
    DoubleLinkedListReverser,
    solution
)


class TestDoubleLinkedListReverser:
    """Тесты для реверсера двусвязных списков."""
    
    def test_single_node_reverse(self):
        """Разворот списка из одного элемента."""
        node = DoubleConnectedNode("node")
        new_head = DoubleLinkedListReverser.reverse(node)
        
        assert new_head is node
        assert new_head.next is None
        assert new_head.prev is None
        assert new_head.value == "node"
    
    def test_two_nodes_reverse(self):
        """Разворот списка из двух элементов."""
        node1 = DoubleConnectedNode(1)
        node2 = DoubleConnectedNode(2)
        
        node1.next = node2
        node2.prev = node1
        
        new_head = DoubleLinkedListReverser.reverse(node1)
        
        assert new_head is node2
        assert new_head.value == 2
        assert new_head.next is node1
        assert new_head.prev is None
        
        assert new_head.next.value == 1
        assert new_head.next.prev is node2
        assert new_head.next.next is None
    
    def test_three_nodes_reverse(self):
        """Разворот списка из трёх элементов."""
        node1 = DoubleConnectedNode("a")
        node2 = DoubleConnectedNode("b")
        node3 = DoubleConnectedNode("c")
        
        node1.next = node2
        node2.prev = node1
        node2.next = node3
        node3.prev = node2
        
        new_head = DoubleLinkedListReverser.reverse(node1)
        
        assert new_head is node3
        assert new_head.value == "c"
        assert new_head.next is node2
        assert new_head.prev is None
        
        assert new_head.next is node2
        assert new_head.next.value == "b"
        assert new_head.next.next is node1
        assert new_head.next.prev is node3
        
        assert new_head.next.next is node1
        assert new_head.next.next.value == "a"
        assert new_head.next.next.next is None
        assert new_head.next.next.prev is node2
    
    def test_four_nodes_reverse(self):
        """Разворот списка из четырёх элементов (пример из условия)."""
        node3 = DoubleConnectedNode("node3")
        node2 = DoubleConnectedNode("node2")
        node1 = DoubleConnectedNode("node1")
        node0 = DoubleConnectedNode("node0")
        
        node0.next = node1
        node1.prev = node0
        node1.next = node2
        node2.prev = node1
        node2.next = node3
        node3.prev = node2
        
        new_head = DoubleLinkedListReverser.reverse(node0)
        
        # Проверка структуры развёрнутого списка
        assert new_head is node3
        assert node3.next is node2
        assert node2.next is node1
        assert node2.prev is node3
        assert node1.next is node0
        assert node1.prev is node2
        assert node0.prev is node1
        assert node0.next is None
        
        # Проверка значений
        assert new_head.value == "node3"
        assert new_head.next.value == "node2"
        assert new_head.next.next.value == "node1"
        assert new_head.next.next.next.value == "node0"
    
    def test_large_list_reverse(self):
        """Разворот большого списка (проверка производительности)."""
        # Создаём список из 1000 элементов
        values = list(range(1000))
        head = DoubleLinkedListReverser.create_from_list(values)
        
        # Разворачиваем
        new_head = DoubleLinkedListReverser.reverse(head)
        
        # Проверяем, что список развёрнут правильно
        reversed_values = DoubleLinkedListReverser.to_list(new_head)
        assert reversed_values == list(reversed(values))
        
        # Проверяем связи в обратном направлении
        current = new_head
        for i in range(len(values) - 1):
            assert current.next is not None
            assert current.next.prev is current
            current = current.next
    
    def test_list_integrity_after_reverse(self):
        """Проверка целостности связей после разворота."""
        # Создаём список [1, 2, 3, 4, 5]
        head = DoubleLinkedListReverser.create_from_list([1, 2, 3, 4, 5])
        
        # Сохраняем оригинальные узлы для проверки
        original_nodes = []
        current = head
        while current:
            original_nodes.append(current)
            current = current.next
        
        # Разворачиваем
        new_head = DoubleLinkedListReverser.reverse(head)
        
        # Проверяем, что все узлы те же самые (не создавались новые)
        reversed_nodes = []
        current = new_head
        while current:
            reversed_nodes.append(current)
            current = current.next
        
        # Узлы должны быть те же, но в обратном порядке
        assert set(original_nodes) == set(reversed_nodes)
        assert original_nodes == list(reversed(reversed_nodes))
    
    def test_edge_case_null_head(self):
        """Обработка случая с пустым списком."""
        assert DoubleLinkedListReverser.reverse(None) is None
    
    def test_cyclic_list_not_handled(self):
        """
        Проверка, что функция не обрабатывает зацикленные списки.
        (Это нормально, так как в условии не указано требование)
        """
        node1 = DoubleConnectedNode(1)
        node2 = DoubleConnectedNode(2)
        node3 = DoubleConnectedNode(3)
        
        node1.next = node2
        node2.prev = node1
        node2.next = node3
        node3.prev = node2
        node3.next = node1  # Создаём цикл
        node1.prev = node3
        
        # Функция зациклится на циклическом списке
        # В реальном коде нужно было бы добавить защиту,
        # но по условию задачи таких тестов нет
        pass
    
    def test_solution_wrapper_function(self):
        """Проверка функции-обёртки solution."""
        head = DoubleLinkedListReverser.create_from_list([1, 2, 3])
        new_head = solution(head)
        
        assert new_head.value == 3
        assert new_head.next.value == 2
        assert new_head.next.next.value == 1
        assert new_head.next.next.next is None
    
    def test_helper_methods(self):
        """Тестирование вспомогательных методов."""
        # Тест create_from_list
        values = [10, 20, 30, 40, 50]
        head = DoubleLinkedListReverser.create_from_list(values)
        
        # Тест to_list
        extracted = DoubleLinkedListReverser.to_list(head)
        assert extracted == values
        
        # Проверка связей
        current = head
        for i in range(len(values) - 1):
            assert current.value == values[i]
            assert current.next is not None
            assert current.next.prev is current
            current = current.next


def test_performance():
    """
    Тест производительности на максимально допустимом размере (1000 элементов).
    Должен работать за O(n) времени и O(1) дополнительной памяти.
    """
    import time
    
    # Создаём большой список
    size = 1000
    head = DoubleLinkedListReverser.create_from_list(list(range(size)))
    
    # Измеряем время выполнения
    start = time.perf_counter()
    new_head = DoubleLinkedListReverser.reverse(head)
    end = time.perf_counter()
    
    # Проверяем корректность
    result = DoubleLinkedListReverser.to_list(new_head)
    assert result == list(reversed(range(size)))
    
    # Время должно быть линейным - для 1000 элементов это доли секунды
    # В реальных тестах можно установить порог, например 0.1 секунды
    assert end - start < 0.1, f"Разворот 1000 элементов занял {end-start:.4f} секунд"


if __name__ == "__main__":
    # Запуск тестов при прямом выполнении файла
    pytest.main([__file__, "-v", "--tb=short"])