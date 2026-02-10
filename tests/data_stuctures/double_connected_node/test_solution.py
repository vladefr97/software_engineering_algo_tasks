import pytest
from tasks.data_structures.double_linked_list_reverse.solution import (
    DoubleConnectedNode,
    solution,
)


def build_list(values):
    """Создаёт двусвязный список из списка значений."""
    if not values:
        return None
    nodes = [DoubleConnectedNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
        nodes[i + 1].prev = nodes[i]
    return nodes[0]


def list_to_values(head):
    """Преобразует двусвязный список в Python-список (только вперёд)."""
    values = []
    current = head
    while current:
        values.append(current.value)
        current = current.next
    return values


# --- Тесты ---

def test_solution_is_callable():
    assert callable(solution)


def test_reverse_empty_list():
    assert solution(None) is None


def test_reverse_single_node():
    node = DoubleConnectedNode("A")
    result = solution(node)
    assert result is node
    assert result.next is None
    assert result.prev is None


def test_reverse_two_nodes():
    head = build_list([1, 2])
    new_head = solution(head)
    assert list_to_values(new_head) == [2, 1]
    assert new_head.prev is None
    assert new_head.next.prev is new_head


def test_reverse_multiple_nodes():
    head = build_list(["A", "B", "C", "D"])
    new_head = solution(head)
    assert list_to_values(new_head) == ["D", "C", "B", "A"]
    # Проверка обратных ссылок
    assert new_head.prev is None
    assert new_head.next.prev is new_head
    assert new_head.next.next.prev is new_head.next
    assert new_head.next.next.next.prev is new_head.next.next
    assert new_head.next.next.next.next is None


def test_manual_links_from_task():
    # Как в условии задачи
    node0 = DoubleConnectedNode("node0")
    node1 = DoubleConnectedNode("node1")
    node2 = DoubleConnectedNode("node2")
    node3 = DoubleConnectedNode("node3")

    node0.next = node1
    node1.prev = node0
    node1.next = node2
    node2.prev = node1
    node2.next = node3
    node3.prev = node2

    new_head = solution(node0)

    assert new_head is node3
    assert node3.next is node2
    assert node2.next is node1
    assert node1.next is node0
    assert node0.next is None

    assert node3.prev is None
    assert node2.prev is node3
    assert node1.prev is node2
    assert node0.prev is node1