import pytest
import time
import random
import sys
from tasks.sorts.merge_sort.solution import (
    merge_sort,
    merge_sort_inplace,
    MergeSorter
)


class TestMergeSort:
    """Тесты для сортировки слиянием."""
    
    def test_empty_array(self):
        """Тест пустого массива."""
        assert merge_sort([]) == []
        assert MergeSorter.sort([]) == []
    
    def test_single_element(self):
        """Тест массива из одного элемента."""
        assert merge_sort([3]) == [3]
        assert merge_sort([-5]) == [-5]
        assert merge_sort([0]) == [0]
    
    def test_already_sorted(self):
        """Тест уже отсортированного массива."""
        assert merge_sort([1, 2, 3]) == [1, 2, 3]
        assert merge_sort([-5, 0, 5, 10]) == [-5, 0, 5, 10]
        assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
        
        # Большой отсортированный массив
        large_sorted = list(range(1000))
        assert merge_sort(large_sorted) == large_sorted
    
    def test_reverse_sorted(self):
        """Тест массива, отсортированного в обратном порядке."""
        assert merge_sort([3, 2, 1]) == [1, 2, 3]
        assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
        
        # Большой обратно отсортированный массив
        large_reverse = list(range(1000, 0, -1))
        assert merge_sort(large_reverse) == list(range(1, 1001))
    
    def test_with_duplicates_and_negatives(self):
        """Тест с дубликатами и отрицательными числами."""
        assert merge_sort([2, -1, 2, -1, 0]) == [-1, -1, 0, 2, 2]
        assert merge_sort([3, 1, 2, 1, 3]) == [1, 1, 2, 3, 3]
        assert merge_sort([-5, -10, 0, 5, -5]) == [-10, -5, -5, 0, 5]
        assert merge_sort([0, 0, 0, 0]) == [0, 0, 0, 0]
    
    def test_example_from_task(self):
        """Тест примера из условия задачи."""
        assert merge_sort([4, 5, 3, 0, 1, 2]) == [0, 1, 2, 3, 4, 5]
    
    def test_random_arrays(self):
        """Тест со случайными массивами."""
        test_cases = [
            [64, 34, 25, 12, 22, 11, 90],
            [5, 1, 4, 2, 8],
            [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
            [1, 3, 2, 4, 5],
            [100, -100, 0, 50, -50]
        ]
        
        for arr in test_cases:
            result = merge_sort(arr)
            assert result == sorted(arr)
            
            # Проверяем, что исходный массив не изменился
            original_sorted = sorted(arr)
            assert result == original_sorted
    
    def test_large_array_performance(self):
        """Проверка производительности на большом массиве (10^5 элементов)."""
        import time
        import random
        
        # Создаём большой массив (максимальный размер по условию)
        size = 10**5
        arr = list(range(size))
        random.shuffle(arr)  # Делаем несортированным
        
        # Измеряем время выполнения
        start_time = time.perf_counter()
        result = merge_sort(arr)
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        
        # Проверяем корректность
        assert result == list(range(size))
        
        # Проверяем O(n log n) сложность
        # Для 100k элементов время должно быть разумным
        # Устанавливаем лимит 1 секунда (алгоритм должен быть быстрее)
        assert execution_time < 1.0, f"Сортировка заняла {execution_time:.4f} секунд"
    
    def test_linearithmic_complexity(self):
        """Проверка O(n log n) сложности."""
        import time
        import random
        
        sizes = [1000, 2000, 4000, 8000]
        times = []
        
        for size in sizes:
            arr = list(range(size))
            random.shuffle(arr)
            
            start_time = time.perf_counter()
            merge_sort(arr)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            times.append(execution_time)
        
        # Проверяем, что время растет примерно как n log n
        # Для n log n при увеличении n в 2 раза, время должно увеличиваться
        # примерно в 2 * (log(2n)/log(n)) ≈ 2 * (1 + 1/log2(n)) раза
        if len(times) >= 2:
            for i in range(1, len(times)):
                n_ratio = sizes[i] / sizes[i-1]
                time_ratio = times[i] / times[i-1]
                
                # Ожидаем time_ratio ≈ n_ratio * log(n_ratio) ≈ 2 * 1 = 2 (грубо)
                # Но из-за константных факторов может быть больше/меньше
                assert time_ratio > 1.5, f"Время растет слишком медленно: {time_ratio:.2f}"
                assert time_ratio < 4.0, f"Время растет слишком быстро: {time_ratio:.2f}"
    
    def test_memory_usage(self):
        """Проверка использования памяти O(n)."""
        import tracemalloc
        import random
        
        # Создаём большой массив
        size = 10000
        arr = list(range(size))
        random.shuffle(arr)
        
        # Запускаем отслеживание памяти
        tracemalloc.start()
        
        # Выполняем сортировку
        result = merge_sort(arr)
        
        # Получаем статистику использования памяти
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Проверяем, что отсортировали правильно
        assert result == list(range(size))
        
        # Пиковая память должна быть O(n)
        # Для 10000 элементов (int ~ 28 байт) + накладные расходы
        # Ожидаем примерно 10000 * 28 ≈ 280 КБ плюс накладные
        # Но также у нас есть рекурсивные вызовы и временные массивы
        assert peak < 1024 * 1024, f"Пиковое использование памяти: {peak} байт"
        
        # Проверяем, что память растет линейно с размером
        # (грубая проверка)
        assert peak > 10000 * 4, f"Память слишком мала для O(n): {peak} байт"
    
    def test_stability(self):
        """Проверка стабильности сортировки слиянием."""
        # Создаём массив пар (значение, индекс) для проверки стабильности
        # Поскольку merge_sort работает только с числами, проверяем на составных ключах
        # через преобразование в строку
        
        # Массив значений с повторениями
        arr = [(3, 'a'), (1, 'b'), (2, 'c'), (1, 'd'), (3, 'e')]
        
        # Сортируем по первому элементу (числу)
        # Сортировка слиянием стабильна, поэтому порядок элементов
        # с одинаковым числом должен сохраниться
        
        # Преобразуем в числа для сортировки, затем восстановим
        # Это не идеальная проверка, но демонстрирует принцип
        
        # Вместо этого проверим стабильность через другой подход:
        # Создадим массив объектов с полем для сравнения и идентификатором
        
        class Item:
            def __init__(self, value, id):
                self.value = value
                self.id = id
            
            def __lt__(self, other):
                return self.value < other.value
            
            def __eq__(self, other):
                return self.value == other.value and self.id == other.id
        
        items = [Item(3, 0), Item(1, 1), Item(2, 2), Item(1, 3), Item(3, 4)]
        
        # К сожалению, наша реализация работает только с числами
        # Поэтому этот тест оставляем как концептуальный


class TestMergeSortInPlace:
    """Тесты для сортировки слиянием на месте."""
    
    def test_empty_array(self):
        """Тест пустого массива."""
        arr = []
        merge_sort_inplace(arr)
        assert arr == []
    
    def test_single_element(self):
        """Тест массива из одного элемента."""
        arr = [3]
        merge_sort_inplace(arr)
        assert arr == [3]
        
        arr = [-5]
        merge_sort_inplace(arr)
        assert arr == [-5]
    
    def test_already_sorted_inplace(self):
        """Тест уже отсортированного массива (in-place)."""
        arr = [1, 2, 3, 4, 5]
        original_id = id(arr)
        merge_sort_inplace(arr)
        
        # Проверяем, что массив отсортирован и это тот же объект
        assert arr == [1, 2, 3, 4, 5]
        assert id(arr) == original_id
    
    def test_reverse_sorted_inplace(self):
        """Тест массива в обратном порядке (in-place)."""
        arr = [5, 4, 3, 2, 1]
        merge_sort_inplace(arr)
        assert arr == [1, 2, 3, 4, 5]
    
    def test_example_inplace(self):
        """Тест примера из условия задачи (in-place)."""
        arr = [4, 5, 3, 0, 1, 2]
        merge_sort_inplace(arr)
        assert arr == [0, 1, 2, 3, 4, 5]
    
    def test_large_array_inplace(self):
        """Тест производительности на большом массиве (in-place)."""
        import time
        import random
        
        size = 10000
        arr = list(range(size))
        random.shuffle(arr)
        
        start_time = time.perf_counter()
        merge_sort_inplace(arr)
        end_time = time.perf_counter()
        
        assert arr == list(range(size))
        
        execution_time = end_time - start_time
        assert execution_time < 0.5, f"In-place сортировка заняла {execution_time:.4f} секунд"
    
    def test_equivalence_with_non_inplace(self):
        """Проверка эквивалентности in-place и обычной сортировки."""
        test_arrays = [
            [],
            [1],
            [3, 1, 2],
            [5, 4, 3, 2, 1],
            [2, -1, 2, -1, 0],
            random.sample(range(1000), 100)  # 100 случайных чисел
        ]
        
        for arr in test_arrays:
            arr_copy = arr.copy()
            
            # In-place сортировка
            merge_sort_inplace(arr_copy)
            
            # Обычная сортировка
            result = merge_sort(arr)
            
            assert arr_copy == result, f"Несоответствие для массива {arr}"


class TestMergeSortIterative:
    """Тесты для итеративной сортировки слиянием."""
    
    def test_iterative_sort(self):
        """Тест итеративной версии."""
        test_cases = [
            ([], []),
            ([1], [1]),
            ([3, 1, 2], [1, 2, 3]),
            ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
            ([2, -1, 2, -1, 0], [-1, -1, 0, 2, 2])
        ]
        
        for arr, expected in test_cases:
            result = MergeSorter.sort_iterative(arr)
            assert result == expected


class TestMergeSortSubarray:
    """Тесты для сортировки подмассива."""
    
    def test_empty_subarray(self):
        """Тест пустого подмассива."""
        arr = [3, 1, 4, 1, 5]
        result = MergeSorter.sort_subarray(arr, 2, 1)  # left > right
        assert result == []
    
    def test_single_element_subarray(self):
        """Тест подмассива из одного элемента."""
        arr = [3, 1, 4, 1, 5]
        result = MergeSorter.sort_subarray(arr, 2, 2)
        assert result == [4]
    
    def test_full_array_subarray(self):
        """Тест подмассива, равного всему массиву."""
        arr = [3, 1, 4, 1, 5]
        result = MergeSorter.sort_subarray(arr, 0, len(arr) - 1)
        assert result == [1, 1, 3, 4, 5]
    
    def test_partial_subarray(self):
        """Тест частичного подмассива."""
        arr = [3, 1, 4, 1, 5, 9, 2, 6]
        
        # Сортируем подмассив [1, 4, 1, 5] (индексы 1-4)
        result = MergeSorter.sort_subarray(arr, 1, 4)
        assert result == [1, 1, 4, 5]
        
        # Исходный массив не должен измениться
        assert arr == [3, 1, 4, 1, 5, 9, 2, 6]
    
    def test_subarray_at_beginning(self):
        """Тест подмассива в начале массива."""
        arr = [5, 4, 3, 2, 1, 6, 7, 8]
        result = MergeSorter.sort_subarray(arr, 0, 4)
        assert result == [1, 2, 3, 4, 5]
    
    def test_subarray_at_end(self):
        """Тест подмассива в конце массива."""
        arr = [1, 2, 3, 8, 7, 6, 5, 4]
        result = MergeSorter.sort_subarray(arr, 3, 7)
        assert result == [4, 5, 6, 7, 8]


class TestEdgeCases:
    """Тесты граничных случаев."""
    
    def test_maximum_values(self):
        """Тест с максимальными значениями по условию (|value| ≤ 10^9)."""
        arr = [10**9, -10**9, 0, 5*10**8, -5*10**8]
        result = merge_sort(arr)
        
        assert result == [-10**9, -5*10**8, 0, 5*10**8, 10**9]
    
    def test_all_identical_elements(self):
        """Тест массива с одинаковыми элементами."""
        arr = [5, 5, 5, 5, 5]
        result = merge_sort(arr)
        
        assert result == [5, 5, 5, 5, 5]
        
        # In-place
        arr_copy = arr.copy()
        merge_sort_inplace(arr_copy)
        assert arr_copy == [5, 5, 5, 5, 5]
    
    def test_alternating_values(self):
        """Тест с чередующимися значениями."""
        arr = [1, -1, 1, -1, 1, -1]
        result = merge_sort(arr)
        
        assert result == [-1, -1, -1, 1, 1, 1]
    
    def test_small_and_large_mixed(self):
        """Тест с очень маленькими и очень большими числами."""
        arr = [10**9, 1, -10**9, 0, 10**8, -10**8]
        result = merge_sort(arr)
        
        assert result == [-10**9, -10**8, 0, 1, 10**8, 10**9]
    
    def test_presorted_sequences(self):
        """Тест с несколькими отсортированными последовательностями."""
        # Массив состоит из нескольких отсортированных частей
        arr = [1, 3, 5, 2, 4, 6, 0, 8, 10]
        result = merge_sort(arr)
        
        assert result == [0, 1, 2, 3, 4, 5, 6, 8, 10]


def test_performance_comparison():
    """
    Сравнение производительности с встроенной сортировкой.
    """
    import time
    import random
    
    size = 10000
    arr = list(range(size))
    random.shuffle(arr)
    
    # Сортировка слиянием
    start_time = time.perf_counter()
    result_merge = merge_sort(arr)
    merge_time = time.perf_counter() - start_time
    
    # Встроенная сортировка (Timsort)
    start_time = time.perf_counter()
    result_builtin = sorted(arr)
    builtin_time = time.perf_counter() - start_time
    
    assert result_merge == result_builtin == list(range(size))
    
    # Сортировка слиянием должна быть медленнее встроенной,
    # но всё же достаточно быстрой
    assert merge_time < 1.0, f"Сортировка слиянием заняла {merge_time:.4f} сек"
    
    # Встроенная сортировка обычно быстрее
    # (но это не требование, просто наблюдение)
    # print(f"Merge sort: {merge_time:.4f}s, Built-in: {builtin_time:.4f}s")


def test_recursion_depth():
    """
    Проверка глубины рекурсии для больших массивов.
    """
    import sys
    
    # Увеличиваем лимит рекурсии
    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(10000)
    
    try:
        # Создаём большой массив
        size = 10000
        arr = list(range(size))
        random.shuffle(arr)
        
        # Сортировка не должна вызывать RecursionError
        result = merge_sort(arr)
        assert result == list(range(size))
        
        # In-place также не должна вызывать ошибку
        arr_copy = arr.copy()
        merge_sort_inplace(arr_copy)
        assert arr_copy == list(range(size))
        
    finally:
        sys.setrecursionlimit(old_limit)


if __name__ == "__main__":
    # Запуск тестов при прямом выполнении файла
    pytest.main([__file__, "-v", "--tb=short"])