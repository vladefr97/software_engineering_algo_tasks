from tasks.recursion.binary_search.solution import binary_search


def test_binary_search():
    arr = [1, 2, 2, 4, 7]
    assert binary_search(arr, 2) in (1, 2)

    arr = [1, 3, 5]
    assert binary_search(arr, 2) == -1

    assert binary_search([], 10) == -1
    assert binary_search([1], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4