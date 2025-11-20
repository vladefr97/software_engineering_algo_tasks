from tasks.data_stuctures.double_connected_node.solution import solution, Node

def build_list(values):
    head = Node(values[0])
    curr = head
    for v in values[1:]:
        node = Node(v)
        curr.next = node
        node.prev = curr
        curr = node
    return head

def to_list(head):
    result = []
    while head:
        result.append(head.value)
        head = head.next
    return result

def test_reverse_two_nodes():
    head = build_list([1, 2])
    new_head = solution(head)
    assert to_list(new_head) == [2, 1]

def test_reverse_three_nodes():
    head = build_list([1, 2, 3])
    new_head = solution(head)
    assert to_list(new_head) == [3, 2, 1]

def test_reverse_single_node():
    head = Node(1)
    new_head = solution(head)
    assert new_head.value == 1