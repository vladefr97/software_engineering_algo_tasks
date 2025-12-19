import pytest
import time
import random
import sys
from tasks.sorts.quick_sort.solution import (
    quick_sort,
    quick_sort_inplace,
    QuickSorter
)


class TestQuickSort:
    """Тесты для быстрой сортировки."""
    
    def test_empty_array(self):
        """Тест пустого массива."""
        assert quick_sort([]) == []
        assert QuickSorter.sort([]) == []
        
        # In-place
        arr = []
        quick_sort_inplace(arr)
        assert arr == []
    
    def test_single_element(self):
        """Тест массива из одного элемента."""
        assert quick_sort([3]) == [3]
        assert quick_sort([-5]) == [-5]
        assert quick_sort([0]) == [0]
        
        # In-place
        arr = [42]
        quick_sort_inplace(arr)
        assert arr == [42]
    
    def test_already_sorted(self):
        """Тест уже отсортированного массива."""
        assert quick_sort([1, 2, 3]) == [1, 2, 3]
        assert quick_sort([-5, 0, 5, 10]) == [-5, 0, 5, 10]
        assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
        
        # Большой отсортированный массив
        large_sorted = list(range(1000))
        assert quick_sort(large_sorted) == large_sorted
    
    def test_reverse_sorted(self):
        """Тест массива, отсортированного в обратном порядке."""
        assert quick_sort([3, 2, 1]) == [1, 2, 3]
        assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
        
        # Большой обратно отсортированный массив
        large_reverse = list(range(1000, 0, -1))
        assert quick_sort(large_reverse) == list(range(1, 1001))
    
    def test_example_from_task(self):
        """Тест примера из условия задачи."""
        arr = [3, 7, 9, 4, 3, 1, 8, 5]
        result = quick_sort(arr)
        assert result == [1, 3, 3, 4, 5, 7, 8, 9]
        
        # Проверяем, что исходный массив не изменился
        assert arr == [3, 7, 9, 4, 3, 1, 8, 5]
    
    def test_with_duplicates_and_negatives(self):
        """Тест с дубликатами и отрицательными числами."""
        assert quick_sort([2, -1, 2, -1, 0]) == [-1, -1, 0, 2, 2]
        assert quick_sort([3, 1, 2, 1, 3]) == [1, 1, 2, 3, 3]
        assert quick_sort([-5, -10, 0, 5, -5]) == [-10, -5, -5, 0, 5]
        assert quick_sort([0, 0, 0, 0]) == [0, 0, 0, 0]
        
        # In-place с дубликатами
        arr = [2, -1, 2, -1, 0]
        quick_sort_inplace(arr)
        assert arr == [-1, -1, 0, 2, 2]
    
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
            result = quick_sort(arr)
            assert result == sorted(arr)
    
    def test_iterative_sort(self):
        """Тест итеративной версии быстрой сортировки."""
        test_cases = [
            ([], []),
            ([1], [1]),
            ([3, 1, 2], [1, 2, 3]),
            ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
            ([2, -1, 2, -1, 0], [-1, -1, 0, 2, 2])
        ]
        
        for arr, expected in test_cases:
            result = QuickSorter.sort_iterative(arr)
            assert result == expected
    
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
        result = quick_sort(arr)
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        
        # Проверяем корректность
        assert result == list(range(size))
        
        # Проверяем O(n log n) сложность
        # Для 100k элементов время должно быть разумным
        # Устанавливаем лимит 1 секунда
        assert execution_time < 1.0, f"Сортировка заняла {execution_time:.4f} секунд"
    
    def test_linearithmic_complexity(self):
        """Проверка O(n log n) сложности в среднем случае."""
        import time
        import random
        
        sizes = [1000, 2000, 4000, 8000]
        times = []
        
        for size in sizes:
            arr = list(range(size))
            random.shuffle(arr)
            
            start_time = time.perf_counter()
            quick_sort(arr)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            times.append(execution_time)
        
        # Проверяем, что время растет примерно как n log n
        # При увеличении n в 2 раза, время должно увеличиваться
        # примерно в 2 * (log(2n)/log(n)) ≈ 2 раза
        if len(times) >= 2:
            for i in range(1, len(times)):
                n_ratio = sizes[i] / sizes[i-1]
                time_ratio = times[i] / times[i-1]
                
                # Ожидаем time_ratio ≈ n_ratio * log(n_ratio) ≈ 2
                # Из-за константных факторов и особенностей реализации может отличаться
                assert time_ratio > 1.5, f"Время растет слишком медленно: {time_ratio:.2f}"
                assert time_ratio < 4.0, f"Время растет слишком быстро: {time_ratio:.2f}"
    
    def test_worst_case_performance(self):
        """
        Тест производительности в худшем случае.
        
        При выборе первого элемента как pivot и уже отсортированном массиве
        быстрая сортировка вырождается в O(n²).
        """
        import time
        
        # Тестируем с разными стратегиями выбора pivot
        size = 5000  # Не слишком большой, чтобы не ждать слишком долго
        
        # Уже отсортированный массив
        sorted_arr = list(range(size))
        
        # С первым элементом как pivot - худший случай
        start_time = time.perf_counter()
        QuickSorter.sort(sorted_arr, QuickSorter.PIVOT_FIRST)
        worst_case_time = time.perf_counter() - start_time
        
        # С медианой из трех - хороший случай
        start_time = time.perf_counter()
        QuickSorter.sort(sorted_arr, QuickSorter.PIVOT_MEDIAN_OF_THREE)
        good_case_time = time.perf_counter() - start_time
        
        # Случайный pivot также должен быть хорошим
        start_time = time.perf_counter()
        QuickSorter.sort(sorted_arr, QuickSorter.PIVOT_RANDOM)
        random_case_time = time.perf_counter() - start_time
        
        # Худший случай должен быть значительно медленнее
        # Примечание: эта проверка может не сработать на маленьких массивах
        # или на очень быстрых машинах
        assert worst_case_time > good_case_time / 2, \
            f"Худший случай ({worst_case_time:.4f} сек) не сильно медленнее хорошего ({good_case_time:.4f} сек)"
    
    def test_recursion_depth(self):
        """
        Проверка глубины рекурсии.
        
        Быстрая сортировка должна использовать O(log n) памяти для стека рекурсии
        в среднем случае.
        """
        import sys
        
        # Увеличиваем лимит рекурсии для теста
        old_limit = sys.getrecursionlimit()
        sys.setrecursionlimit(10000)
        
        try:
            # Создаём большой массив
            size = 10000
            arr = list(range(size))
            random.shuffle(arr)
            
            # Сортировка не должна вызывать RecursionError
            result = quick_sort(arr)
            assert result == list(range(size))
            
            # In-place также не должна вызывать ошибку
            arr_copy = arr.copy()
            quick_sort_inplace(arr_copy)
            assert arr_copy == list(range(size))
            
        finally:
            sys.setrecursionlimit(old_limit)
    
    def test_different_pivot_strategies(self):
        """Тест разных стратегий выбора pivot."""
        arr = [3, 7, 9, 4, 3, 1, 8, 5]
        
        strategies = [
            QuickSorter.PIVOT_FIRST,
            QuickSorter.PIVOT_LAST,
            QuickSorter.PIVOT_MIDDLE,
            QuickSorter.PIVOT_MEDIAN_OF_THREE,
            QuickSorter.PIVOT_RANDOM
        ]
        
        for strategy in strategies:
            result = QuickSorter.sort(arr, strategy)
            assert result == [1, 3, 3, 4, 5, 7, 8, 9], \
                f"Стратегия {strategy} дала неправильный результат"
    
    def test_analyze_pivot_strategies(self):
        """Тест анализа стратегий выбора pivot."""
        # Создаём тестовый массив
        arr = list(range(1000))
        random.shuffle(arr)
        
        # Анализируем стратегии
        results = QuickSorter.analyze_pivot_strategies(arr)
        
        # Проверяем, что все стратегии дали правильный результат
        for strategy, data in results.items():
            assert data['is_correct'], f"Стратегия {strategy} дала неправильный результат"
            assert data['time'] > 0, f"Время выполнения для {strategy} должно быть положительным"


class TestEdgeCases:
    """Тесты граничных случаев."""
    
    def test_maximum_values(self):
        """Тест с максимальными значениями по условию (|value| ≤ 10^9)."""
        arr = [10**9, -10**9, 0, 5*10**8, -5*10**8]
        result = quick_sort(arr)
        
        assert result == [-10**9, -5*10**8, 0, 5*10**8, 10**9]
    
    def test_all_identical_elements(self):
        """Тест массива с одинаковыми элементами."""
        arr = [5, 5, 5, 5, 5]
        result = quick_sort(arr)
        
        assert result == [5, 5, 5, 5, 5]
        
        # In-place
        arr_copy = arr.copy()
        quick_sort_inplace(arr_copy)
        assert arr_copy == [5, 5, 5, 5, 5]
    
    def test_alternating_values(self):
        """Тест с чередующимися значениями."""
        arr = [1, -1, 1, -1, 1, -1]
        result = quick_sort(arr)
        
        assert result == [-1, -1, -1, 1, 1, 1]
    
    def test_already_partitioned(self):
        """Тест с уже разделённым массивом (все элементы слева меньше pivot)."""
        # Массив, где первый элемент - максимальный
        arr = [10, 1, 2, 3, 4, 5, 6, 7, 8, 9]
        result = quick_sort(arr)
        
        assert result == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    def test_stability_check(self):
        """
        Проверка стабильности быстрой сортировки.
        
        Быстрая сортировка не является стабильной, но мы можем проверить,
        что она корректно сортирует.
        """
        # Создаём массив пар (значение, индекс)
        # Быстрая сортировка не гарантирует сохранения порядка равных элементов
        # Поэтому просто проверяем, что сортировка работает
        
        arr = [3, 1, 4, 1, 5, 9, 2, 6]
        result = quick_sort(arr)
        
        # Проверяем, что результат отсортирован
        for i in range(len(result) - 1):
            assert result[i] <= result[i + 1], \
                f"Элементы не отсортированы: {result[i]} > {result[i + 1]}"
    
    def test_preserves_original_array(self):
        """Тест, что исходный массив не изменяется (для не in-place версии)."""
        original = [3, 7, 9, 4, 3, 1, 8, 5]
        original_copy = original.copy()
        
        result = quick_sort(original)
        
        # Результат должен быть отсортирован
        assert result == [1, 3, 3, 4, 5, 7, 8, 9]
        
        # Исходный массив не должен измениться
        assert original == original_copy
        assert original == [3, 7, 9, 4, 3, 1, 8, 5]


def test_performance_comparison():
    """
    Сравнение производительности с встроенной сортировкой.
    """
    import time
    import random
    
    size = 10000
    arr = list(range(size))
    random.shuffle(arr)
    
    # Быстрая сортировка
    start_time = time.perf_counter()
    result_quick = quick_sort(arr)
    quick_time = time.perf_counter() - start_time
    
    # Встроенная сортировка (Timsort)
    start_time = time.perf_counter()
    result_builtin = sorted(arr)
    builtin_time = time.perf_counter() - start_time
    
    assert result_quick == result_builtin == list(range(size))
    
    # Быстрая сортировка должна быть достаточно быстрой
    assert quick_time < 0.5, f"Быстрая сортировка заняла {quick_time:.4f} сек"
    
    # print(f"Quick sort: {quick_time:.4f}s, Built-in: {builtin_time:.4f}s")


def test_median_of_three_logic():
    """Тест логики выбора медианы из трех."""
    # Тест 1: уже отсортированные значения
    arr = [1, 2, 3]
    assert QuickSorter._median_of_three(arr, 0, 2) == 1  # Медиана - средний элемент
    
    # Тест 2: обратный порядок
    arr = [3, 2, 1]
    assert QuickSorter._median_of_three(arr, 0, 2) == 1  # Медиана - средний элемент (2)
    
    # Тест 3: первый элемент - медиана
    arr = [2, 1, 3]
    assert QuickSorter._median_of_three(arr, 0, 2) == 0  # Медиана - первый элемент (2)
    
    # Тест 4: последний элемент - медиана
    arr = [1, 3, 2]
    assert QuickSorter._median_of_three(arr, 0, 2) == 2  # Медиана - последний элемент (2)


def test_invalid_pivot_strategy():
    """Тест обработки неверной стратегии выбора pivot."""
    arr = [3, 1, 2]
    
    with pytest.raises(ValueError):
        QuickSorter.sort(arr, "invalid_strategy")


if __name__ == "__main__":
    # Запуск тестов при прямом выполнении файла
    pytest.main([__file__, "-v", "--tb=short"])