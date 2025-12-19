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


class LinkedListPrinter:
    """Принтер для односвязных списков."""
    
    @staticmethod
    def print_list(head: Node) -> None:
        """
        Печатает все элементы односвязного списка.
        
        Args:
            head: Голова односвязного списка
            
        Time Complexity: O(n)
        Space Complexity: O(1)
        
        Example:
            >>> node1 = Node(1)
            >>> node2 = Node(2)
            >>> node1.next_item = node2
            >>> LinkedListPrinter.print_list(node1)
            1
            2
        """
        current = head
        
        while current is not None:
            print(current.value)
            current = current.next_item
    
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


def solution(node: Node) -> None:
    """
    Печатает все элементы односвязного списка.
    
    Args:
        node: Голова односвязного списка
        
    Returns:
        None
    """
    LinkedListPrinter.print_list(node)