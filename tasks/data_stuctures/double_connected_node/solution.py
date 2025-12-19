class DoubleConnectedNode:
    """
    Узел двусвязного списка.
    
    Attributes:
        value: Значение узла
        next: Ссылка на следующий узел
        prev: Ссылка на предыдущий узел
    """
    
    def __init__(self, value, next=None, prev=None):
        self.value = value
        self.next = next
        self.prev = prev
        
    def __repr__(self):
        """Строковое представление узла для отладки."""
        return f"Node({self.value})"


class DoubleLinkedListReverser:
    """Реверсер двусвязных списков."""
    
    @staticmethod
    def reverse(head: DoubleConnectedNode) -> DoubleConnectedNode:
        """
        Разворачивает двусвязный список и возвращает новую голову.
        
        Args:
            head: Голова исходного двусвязного списка
            
        Returns:
            Голова развёрнутого списка
            
        Time Complexity: O(n)
        Space Complexity: O(1)
            
        Example:
            >>> node1 = DoubleConnectedNode(1)
            >>> node2 = DoubleConnectedNode(2)
            >>> node1.next = node2
            >>> node2.prev = node1
            >>> new_head = DoubleLinkedListReverser.reverse(node1)
            >>> new_head.value
            2
            >>> new_head.next.value
            1
        """
        if not head:
            return None
            
        current = head
        previous = None
        
        # Проходим по всему списку, меняя связи
        while current:
            # Сохраняем ссылку на следующий узел до изменения
            next_node = current.next
            
            # Меняем связи текущего узла
            current.next = previous
            current.prev = next_node
            
            # Переходим к следующему узлу
            previous = current
            current = next_node
            
        # previous теперь указывает на новую голову
        return previous
    
    @staticmethod
    def create_from_list(values: list) -> DoubleConnectedNode:
        """
        Создаёт двусвязный список из списка значений.
        
        Args:
            values: Список значений для узлов
            
        Returns:
            Голова созданного списка
        """
        if not values:
            return None
            
        head = DoubleConnectedNode(values[0])
        current = head
        
        for value in values[1:]:
            new_node = DoubleConnectedNode(value)
            current.next = new_node
            new_node.prev = current
            current = new_node
            
        return head
    
    @staticmethod
    def to_list(head: DoubleConnectedNode) -> list:
        """
        Преобразует двусвязный список в обычный список значений.
        
        Args:
            head: Голова списка
            
        Returns:
            Список значений в порядке от головы к хвосту
        """
        result = []
        current = head
        
        while current:
            result.append(current.value)
            current = current.next
            
        return result


def solution(node: DoubleConnectedNode) -> DoubleConnectedNode:
    """
    Функция-обёртка для разворота двусвязного списка.
    
    Args:
        node: Голова двусвязного списка
        
    Returns:
        Голова развёрнутого списка
    """
    return DoubleLinkedListReverser.reverse(node)