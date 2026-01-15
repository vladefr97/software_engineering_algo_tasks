class DoubleConnectedNode:
    def __init__(self, value, next=None, prev=None):
        self.value = value
        self.next = next
        self.prev = prev


def solution(head: DoubleConnectedNode) -> DoubleConnectedNode:
    """
    Разворачивает двусвязный список

    Алгоритм:
    - Проходим по списку.
    - В каждом узле меняем местами next и prev.
    - После обмена current.prev указывает на следующий узел исходного списка.
    - Последний обработанный узел становится новой головой.
    """
    current = head
    new_head = None
    while current:
        current.prev, current.next = current.next, current.prev
        new_head = current
        current = current.prev
    return new_head