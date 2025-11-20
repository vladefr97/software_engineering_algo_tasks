from tasks.sorts.insertion_sort.solution import insertion_sort

def test_insertion_sort():
    assert insertion_sort([]) == []
    assert insertion_sort([3]) == [3]
    assert insertion_sort([9, 5, 1, 4, 3]) == [1, 3, 4, 5, 9]
    assert insertion_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert insertion_sort([2, -1, 2, -1, 0]) == [-1, -1, 0, 2, 2]