class Node:
    """
    Узел односвязного списка.
    
    Attributes:
        value: Значение узла
        next_item: Ссылка на следующий узел
    """
    
    def __init__(self, value, next_item=None):
        self.value = value
        self.next_item = next_item


class LinkedListDeleter:
    """Удалятель элементов из односвязного списка."""
    
    @staticmethod
    def delete_by_index(head: Node, idx: int) -> Node:
        """
        Удаляет элемент из односвязного списка по индексу.
        
        Args:
            head: Голова односвязного списка
            idx: Индекс удаляемого элемента (нумерация с 0)
            
        Returns:
            Голова обновлённого списка после удаления
            
        Time Complexity: O(n)
        Space Complexity: O(1)
            
        Example:
            >>> node1 = Node(1)
            >>> node2 = Node(2)
            >>> node3 = Node(3)
            >>> node1.next_item = node2
            >>> node2.next_item = node3
            >>> new_head = LinkedListDeleter.delete_by_index(node1, 1)
            >>> new_head.value
            1
            >>> new_head.next_item.value
            3
        """
        # Обработка удаления головы (индекс 0)
        if idx == 0:
            return head.next_item
        
        # Ищем узел перед удаляемым
        current = head
        position = 0
        
        # Проходим до узла, предшествующего удаляемому
        while current is not None and position < idx - 1:
            current = current.next_item
            position += 1
        
        # Если нашли узел перед удаляемым и у него есть следующий узел
        if current is not None and current.next_item is not None:
            # Пропускаем удаляемый узел
            current.next_item = current.next_item.next_item
        
        # Возвращаем исходную голову (не изменилась, если удаляли не голову)
        return head
    
    @staticmethod
    def create_from_list(values: list) -> Node:
        """
        Создаёт односвязный список из списка значений.
        
        Args:
            values: Список значений для узлов
            
        Returns:
            Голова созданного списка
        """
        if not values:
            return None
            
        head = Node(values[0])
        current = head
        
        for value in values[1:]:
            new_node = Node(value)
            current.next_item = new_node
            current = new_node
            
        return head
    
    @staticmethod
    def to_list(head: Node) -> list:
        """
        Преобразует односвязный список в обычный список значений.
        
        Args:
            head: Голова списка
            
        Returns:
            Список значений в порядке от головы к хвосту
        """
        result = []
        current = head
        
        while current is not None:
            result.append(current.value)
            current = current.next_item
            
        return result


def solution(node: Node, idx: int) -> Node:
    """
    Удаляет элемент из односвязного списка по заданному индексу.
    
    Args:
        node: Голова односвязного списка
        idx: Индекс удаляемого элемента (нумерация с 0)
        
    Returns:
        Голова обновлённого списка после удаления
    """
    return LinkedListDeleter.delete_by_index(node, idx)