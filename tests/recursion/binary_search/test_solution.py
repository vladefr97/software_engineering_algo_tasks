import pytest
import time
import sys
from tasks.recursion.binary_search.solution import (
    binary_search,
    BinarySearch
)


class TestBinarySearch:
    """Тесты для бинарного поиска."""
    
    def test_empty_array(self):
        """Поиск в пустом массиве."""
        assert binary_search([], 10) == -1
        assert BinarySearch.search([], 10) == -1
    
    def test_single_element_found(self):
        """Поиск в массиве из одного элемента, который есть."""
        assert binary_search([5], 5) == 0
        assert BinarySearch.search([5], 5) == 0
    
    def test_single_element_not_found(self):
        """Поиск в массиве из одного элемента, которого нет."""
        assert binary_search([5], 3) == -1
        assert binary_search([5], 7) == -1
    
    def test_multiple_elements_found(self):
        """Поиск элемента в массиве из нескольких элементов."""
        arr = [1, 3, 5, 7, 9, 11, 13]
        
        # Проверяем все элементы
        for i, val in enumerate(arr):
            assert binary_search(arr, val) == i
        
        # Проверяем нечётные элементы
        for i in range(0, len(arr), 2):
            assert binary_search(arr, arr[i]) == i
    
    def test_multiple_elements_not_found(self):
        """Поиск элементов, которых нет в массиве."""
        arr = [2, 4, 6, 8, 10]
        
        # Числа между элементами
        assert binary_search(arr, 1) == -1
        assert binary_search(arr, 3) == -1
        assert binary_search(arr, 5) == -1
        assert binary_search(arr, 7) == -1
        assert binary_search(arr, 9) == -1
        assert binary_search(arr, 11) == -1
    
    def test_example_from_task(self):
        """Тест примера из условия задачи."""
        arr = [1, 2, 2, 4, 7]
        
        # По условию, может вернуть 1 или 2
        result = binary_search(arr, 2)
        assert result in (1, 2)
        
        # Проверяем второй пример
        assert binary_search([1, 3, 5], 2) == -1
    
    def test_duplicate_elements(self):
        """Тест с дублирующимися элементами."""
        arr = [1, 2, 2, 2, 3, 4, 4, 5]
        
        # Для дубликатов может вернуть любой правильный индекс
        result = binary_search(arr, 2)
        assert result in (1, 2, 3)
        
        result = binary_search(arr, 4)
        assert result in (5, 6)
    
    def test_negative_numbers(self):
        """Тест с отрицательными числами."""
        arr = [-10, -7, -5, -3, -1, 0, 2, 4]
        
        for i, val in enumerate(arr):
            assert binary_search(arr, val) == i
        
        # Проверяем отсутствующие
        assert binary_search(arr, -8) == -1
        assert binary_search(arr, 1) == -1
        assert binary_search(arr, 3) == -1
    
    def test_large_numbers(self):
        """Тест с большими числами (до 10^9)."""
        arr = [-10**9, -100, 0, 100, 10**9]
        
        for i, val in enumerate(arr):
            assert binary_search(arr, val) == i
        
        # Граничные значения
        assert binary_search(arr, -10**9 - 1) == -1
        assert binary_search(arr, 10**9 + 1) == -1
    
    def test_large_array_performance(self):
        """Проверка производительности на большом массиве (10^6 элементов)."""
        import time
        
        # Создаём большой отсортированный массив
        size = 10**6
        arr = list(range(size))
        
        # Ищем элемент в начале
        start_time = time.perf_counter()
        result = binary_search(arr, 0)
        end_time = time.perf_counter()
        early_time = end_time - start_time
        
        assert result == 0
        
        # Ищем элемент в середине
        start_time = time.perf_counter()
        result = binary_search(arr, size // 2)
        end_time = time.perf_counter()
        middle_time = end_time - start_time
        
        assert result == size // 2
        
        # Ищем элемент в конце
        start_time = time.perf_counter()
        result = binary_search(arr, size - 1)
        end_time = time.perf_counter()
        late_time = end_time - start_time
        
        assert result == size - 1
        
        # Ищем отсутствующий элемент
        start_time = time.perf_counter()
        result = binary_search(arr, size)
        end_time = time.perf_counter()
        not_found_time = end_time - start_time
        
        assert result == -1
        
        # Все операции должны быть быстрыми (O(log n))
        # Для 10^6 элементов log2(10^6) ≈ 20, операции должны занимать микросекунды
        max_time = 0.001  # 1 миллисекунда
        assert early_time < max_time, f"Поиск в начале занял {early_time:.6f} сек"
        assert middle_time < max_time, f"Поиск в середине занял {middle_time:.6f} сек"
        assert late_time < max_time, f"Поиск в конце занял {late_time:.6f} сек"
        assert not_found_time < max_time, f"Поиск отсутствующего занял {not_found_time:.6f} сек"
    
    def test_logarithmic_complexity(self):
        """Проверка логарифмической сложности."""
        import time
        import math
        
        sizes = [1000, 10000, 100000, 1000000]
        times = []
        
        target = 999999  # Будем искать последний элемент
        
        for size in sizes:
            arr = list(range(size))
            
            start_time = time.perf_counter()
            binary_search(arr, min(target, size - 1))
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            times.append(execution_time)
        
        # Проверяем, что время растет логарифмически, а не линейно
        # Для этого проверяем отношение времен для разных размеров
        # log(1000000) / log(1000) ≈ 2
        # log(100000) / log(1000) ≈ 1.666
        # Мы ожидаем, что время будет расти медленнее, чем линейно
        
        if len(times) >= 3:
            # Отношение времени для 1000000 и 1000
            ratio = times[3] / times[0]
            log_ratio = math.log(1000000) / math.log(1000)  # ≈ 2
            
            # Время должно расти примерно как log(n), так что ratio должно быть около 2
            # Но из-за накладных расходов может быть больше, но точно не 1000
            assert ratio < 10, f"Отношение времён {ratio:.2f} слишком велико для O(log n)"
    
    def test_memory_usage(self):
        """Проверка использования памяти O(1)."""
        import tracemalloc
        
        # Создаём большой массив
        size = 100000
        arr = list(range(size))
        
        # Запускаем отслеживание памяти
        tracemalloc.start()
        
        # Выполняем поиск
        result = binary_search(arr, size // 2)
        
        # Получаем статистику использования памяти
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Проверяем, что нашли элемент
        assert result == size // 2
        
        # Пиковая память должна быть небольшой (несколько килобайт)
        # Алгоритм использует O(1) дополнительной памяти
        assert peak < 1024 * 10, f"Пиковое использование памяти: {peak} байт"


class TestBinarySearchVariants:
    """Тесты для вариантов бинарного поиска."""
    
    def test_first_occurrence(self):
        """Тест поиска первого вхождения."""
        arr = [1, 2, 2, 2, 3, 4, 4, 5]
        
        assert BinarySearch.search_first_occurrence(arr, 2) == 1
        assert BinarySearch.search_first_occurrence(arr, 4) == 5
        assert BinarySearch.search_first_occurrence(arr, 1) == 0
        assert BinarySearch.search_first_occurrence(arr, 5) == 7
        assert BinarySearch.search_first_occurrence(arr, 0) == -1
        assert BinarySearch.search_first_occurrence(arr, 6) == -1
    
    def test_last_occurrence(self):
        """Тест поиска последнего вхождения."""
        arr = [1, 2, 2, 2, 3, 4, 4, 5]
        
        assert BinarySearch.search_last_occurrence(arr, 2) == 3
        assert BinarySearch.search_last_occurrence(arr, 4) == 6
        assert BinarySearch.search_last_occurrence(arr, 1) == 0
        assert BinarySearch.search_last_occurrence(arr, 5) == 7
        assert BinarySearch.search_last_occurrence(arr, 0) == -1
        assert BinarySearch.search_last_occurrence(arr, 6) == -1
    
    def test_search_range(self):
        """Тест поиска диапазона."""
        arr = [1, 2, 2, 2, 3, 4, 4, 5]
        
        assert BinarySearch.search_range(arr, 2) == (1, 3)
        assert BinarySearch.search_range(arr, 4) == (5, 6)
        assert BinarySearch.search_range(arr, 1) == (0, 0)
        assert BinarySearch.search_range(arr, 5) == (7, 7)
        assert BinarySearch.search_range(arr, 0) == (-1, -1)
        assert BinarySearch.search_range(arr, 6) == (-1, -1)
    
    def test_all_variants_consistency(self):
        """Проверка согласованности всех вариантов."""
        arr = [1, 2, 2, 3, 3, 3, 4, 5]
        
        # Стандартный поиск должен находить элемент в диапазоне первого и последнего
        result = BinarySearch.search(arr, 3)
        first = BinarySearch.search_first_occurrence(arr, 3)
        last = BinarySearch.search_last_occurrence(arr, 3)
        
        assert first <= result <= last
        
        # Диапазон должен быть кортежем (первый, последний)
        range_result = BinarySearch.search_range(arr, 3)
        assert range_result == (first, last)


class TestEdgeCases:
    """Тесты граничных случаев."""
    
    def test_array_with_gaps(self):
        """Тест массива с пропусками."""
        arr = [1, 3, 5, 7, 9, 11]
        
        # Числа между элементами
        assert binary_search(arr, 2) == -1
        assert binary_search(arr, 4) == -1
        assert binary_search(arr, 6) == -1
        assert binary_search(arr, 8) == -1
        assert binary_search(arr, 10) == -1
        
        # Граничные значения
        assert binary_search(arr, 0) == -1
        assert binary_search(arr, 12) == -1
    
    def test_large_gaps(self):
        """Тест массива с большими пропусками."""
        arr = [10, 100, 1000, 10000]
        
        assert binary_search(arr, 10) == 0
        assert binary_search(arr, 100) == 1
        assert binary_search(arr, 1000) == 2
        assert binary_search(arr, 10000) == 3
        
        # Пропущенные значения
        assert binary_search(arr, 50) == -1
        assert binary_search(arr, 500) == -1
        assert binary_search(arr, 5000) == -1
    
    def test_identical_elements(self):
        """Тест массива с одинаковыми элементами."""
        arr = [5, 5, 5, 5, 5]
        
        # Любой индекс от 0 до 4
        result = binary_search(arr, 5)
        assert 0 <= result <= 4
        
        assert binary_search(arr, 4) == -1
        assert binary_search(arr, 6) == -1
    
    def test_very_small_and_very_large(self):
        """Тест очень маленьких и очень больших чисел."""
        arr = [-10**9, -1000, -1, 0, 1, 1000, 10**9]
        
        for i, val in enumerate(arr):
            assert binary_search(arr, val) == i
        
        # За пределами
        assert binary_search(arr, -10**9 - 1) == -1
        assert binary_search(arr, 10**9 + 1) == -1
    
    def test_overflow_prevention(self):
        """Тест предотвращения переполнения при вычислении mid."""
        # Создаём массив максимального размера (10^6)
        size = 10**6
        arr = list(range(size))
        
        # Ищем элементы в разных позициях
        # Если бы использовалось (left + right) // 2, могло бы быть переполнение
        # Но мы используем left + (right - left) // 2
        
        # Ищем элемент в конце массива
        result = binary_search(arr, size - 1)
        assert result == size - 1
        
        # Ищем элемент в начале
        result = binary_search(arr, 0)
        assert result == 0
        
        # Ищем элемент в середине
        result = binary_search(arr, size // 2)
        assert result == size // 2


def test_performance_comparison():
    """
    Сравнение производительности бинарного поиска и линейного поиска.
    """
    import time
    
    size = 100000
    arr = list(range(size))
    
    # Бинарный поиск
    start_time = time.perf_counter()
    for _ in range(100):
        binary_search(arr, size // 2)
    binary_time = time.perf_counter() - start_time
    
    # Линейный поиск (встроенный метод index)
    start_time = time.perf_counter()
    for _ in range(100):
        try:
            arr.index(size // 2)
        except ValueError:
            pass
    linear_time = time.perf_counter() - start_time
    
    # Бинарный поиск должен быть значительно быстрее
    # Для 100 операций на массиве 100000 элементов
    assert binary_time < linear_time, \
        f"Бинарный поиск ({binary_time:.4f} сек) медленнее линейного ({linear_time:.4f} сек)"


if __name__ == "__main__":
    # Запуск тестов при прямом выполнении файла
    pytest.main([__file__, "-v", "--tb=short"])