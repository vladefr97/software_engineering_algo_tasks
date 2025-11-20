from tasks.sorts.bubble_sort.solution import bubble_sort


def test_bubble_sort():
    # Уже отсортирован — один снимок
    assert bubble_sort([1, 2, 3]) == [[1, 2, 3]]

    # Полностью в обратном порядке
    assert bubble_sort([3, 2, 1]) == [[2, 1, 3], [1, 2, 3]]

    # Повторы и отрицательные
    assert bubble_sort([7, -2, -1]) == [[-2, -1, 7]]

    # Часть элементов одинаковые
    assert bubble_sort([4, 3, 3, 2]) == [[3, 3, 2, 4], [3, 2, 3, 4], [2, 3, 3, 4]]

    # Одноэлементный массив
    assert bubble_sort([5]) == [[5]]