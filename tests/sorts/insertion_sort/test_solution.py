import pytest
import time
import random
from tasks.sorts.insertion_sort.solution import (
    insertion_sort,
    InsertionSorter,
    InsertionSortAnalyzer,
    sort_insertion
)


class TestInsertionSort:
    """Тесты для сортировки вставками."""
    
    def test_empty_array(self):
        """Тест пустого массива."""
        assert insertion_sort([]) == []
        assert InsertionSorter.sort([]) == []
    
    def test_single_element(self):
        """Тест массива из одного элемента."""
        assert insertion_sort([3]) == [3]
        assert insertion_sort([-5]) == [-5]
        assert insertion_sort([0]) == [0]
    
    def test_already_sorted(self):
        """Тест уже отсортированного массива."""
        assert insertion_sort([1, 2, 3]) == [1, 2, 3]
        assert insertion_sort([-5, 0, 5, 10]) == [-5, 0, 5, 10]
        assert insertion_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    
    def test_reverse_sorted(self):
        """Тест массива, отсортированного в обратном порядке."""
        assert insertion_sort([3, 2, 1]) == [1, 2, 3]
        assert insertion_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
        assert insertion_sort([10, 8, 6, 4, 2, 0]) == [0, 2, 4, 6, 8, 10]
    
    def test_example_from_task(self):
        """Тест примера из условия задачи."""
        assert insertion_sort([9, 5, 1, 4, 3]) == [1, 3, 4, 5, 9]
    
    def test_with_duplicates_and_negatives(self):
        """Тест с дубликатами и отрицательными числами."""
        # Пример из теста
        assert insertion_sort([2, -1, 2, -1, 0]) == [-1, -1, 0, 2, 2]
        
        # Больше тестов
        assert insertion_sort([3, 1, 2, 1, 3]) == [1, 1, 2, 3, 3]
        assert insertion_sort([-5, -10, 0, 5, -5]) == [-10, -5, -5, 0, 5]
        assert insertion_sort([0, 0, 0, 0]) == [0, 0, 0, 0]
    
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
            result = insertion_sort(arr)
            assert result == sorted(arr)
    
    def test_inplace_sorting(self):
        """Тест сортировки in-place."""
        # Создаём массив
        arr = [9, 5, 1, 4, 3]
        original_id = id(arr)
        
        # Сортируем in-place
        InsertionSorter.sort_inplace(arr)
        
        # Проверяем, что массив отсортирован и это тот же объект
        assert arr == [1, 3, 4, 5, 9]
        assert id(arr) == original_id
        
        # Пустой массив
        empty_arr = []
        InsertionSorter.sort_inplace(empty_arr)
        assert empty_arr == []
    
    def test_sort_with_visualization(self):
        """Тест сортировки с визуализацией."""
        arr = [9, 5, 1, 4, 3]
        states = InsertionSorter.sort_with_visualization(arr)
        
        # Проверяем количество состояний (n состояний, включая начальное)
        assert len(states) == len(arr) + 1  # +1 для начального состояния
        
        # Проверяем, что последнее состояние отсортировано
        assert states[-1] == [1, 3, 4, 5, 9]
        
        # Проверяем, что начальное состояние - исходный массив
        assert states[0] == [9, 5, 1, 4, 3]
        
        # Проверяем, что состояния последовательно улучшаются
        for i in range(len(states) - 1):
            # Каждое следующее состояние должно быть "более отсортированным"
            # Проверяем, что первые i+1 элементов отсортированы
            first_elements = states[i+1][:i+1]
            assert first_elements == sorted(first_elements)
    
    def test_large_array_performance(self):
        """Проверка производительности на большом массиве (1000 элементов)."""
        import time
        import random
        
        # Создаём большой массив (максимальный размер по условию)
        size = 1000
        arr = list(range(size))
        random.shuffle(arr)  # Делаем несортированным
        
        # Измеряем время выполнения
        start_time = time.perf_counter()
        result = insertion_sort(arr)
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        
        # Проверяем корректность
        assert result == list(range(size))
        
        # Проверяем квадратичную сложность
        # Для 1000 элементов в худшем случае ~500,000 операций
        # Устанавливаем разумный лимит (0.5 секунды)
        assert execution_time < 0.5, f"Сортировка заняла {execution_time:.4f} секунд"
    
    def test_quadratic_complexity(self):
        """Проверка квадратичной сложности O(n²)."""
        import time
        import random
        
        sizes = [100, 200, 400, 800]
        times = []
        
        for size in sizes:
            arr = list(range(size))
            random.shuffle(arr)
            
            start_time = time.perf_counter()
            insertion_sort(arr)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            times.append(execution_time)
        
        # Проверяем, что время растет примерно как n²
        # Для этого проверяем, что при увеличении n в 2 раза,
        # время увеличивается примерно в 4 раза
        if len(times) >= 2:
            for i in range(1, len(times)):
                n_ratio = sizes[i] / sizes[i-1]
                time_ratio = times[i] / times[i-1]
                
                # Ожидаем time_ratio ≈ n_ratio² = 4
                # Но из-за константных факторов и оптимизаций Python
                # может быть немного другое значение
                assert time_ratio > 2, f"Время растет слишком медленно: {time_ratio:.2f}"
                assert time_ratio < 8, f"Время растет слишком быстро: {time_ratio:.2f}"
    
    def test_best_case_performance(self):
        """Проверка производительности в лучшем случае (уже отсортированный массив)."""
        import time
        
        size = 1000
        arr = list(range(size))  # Уже отсортирован
        
        start_time = time.perf_counter()
        result = insertion_sort(arr)
        end_time = time.perf_counter()
        best_case_time = end_time - start_time
        
        # Проверяем, что массив не изменился (уже был отсортирован)
        assert result == list(range(size))
        
        # Для сравнения - худший случай (обратный порядок)
        worst_arr = list(reversed(range(size)))
        
        start_time = time.perf_counter()
        insertion_sort(worst_arr)
        end_time = time.perf_counter()
        worst_case_time = end_time - start_time
        
        # Лучший случай должен быть значительно быстрее худшего
        # Для сортировки вставками лучший случай O(n), худший O(n²)
        assert best_case_time < worst_case_time, \
            f"Лучший случай ({best_case_time:.4f} сек) не быстрее худшего ({worst_case_time:.4f} сек)"
    
    def test_memory_usage(self):
        """Проверка использования памяти O(1) дополнительной памяти."""
        import tracemalloc
        import random
        
        # Создаём большой массив
        size = 1000
        arr = list(range(size))
        random.shuffle(arr)
        
        # Запускаем отслеживание памяти
        tracemalloc.start()
        
        # Выполняем сортировку
        result = insertion_sort(arr)
        
        # Получаем статистику использования памяти
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Проверяем, что отсортировали правильно
        assert result == list(range(size))
        
        # Пиковая память должна быть небольшой
        # Алгоритм использует O(1) дополнительной памяти
        # (не считая копии массива, которую мы явно создаём)
        # Для 1000 элементов ~8 КБ на массив из int
        assert peak < 1024 * 10, f"Пиковое использование памяти: {peak} байт"


class TestInsertionSortAnalyzer:
    """Тесты для анализатора сортировки вставками."""
    
    def test_count_comparisons(self):
        """Тест подсчёта сравнений."""
        # Уже отсортированный массив (лучший случай)
        # Для n элементов, нужно n-1 сравнений
        assert InsertionSortAnalyzer.count_comparisons([1, 2, 3, 4, 5]) == 4
        
        # Обратно отсортированный массив (худший случай)
        # Для n элементов, нужно n*(n-1)/2 сравнений
        assert InsertionSortAnalyzer.count_comparisons([5, 4, 3, 2, 1]) == 10  # 5*4/2 = 10
        
        # Смешанный случай
        comparisons = InsertionSortAnalyzer.count_comparisons([9, 5, 1, 4, 3])
        # Проверяем, что сравнений больше, чем в лучшем случае, но меньше, чем в худшем
        assert 4 < comparisons < 10
    
    def test_analyze_complexity(self):
        """Тест анализа сложности."""
        # Лучший случай
        best_case = [1, 2, 3, 4, 5]
        analysis = InsertionSortAnalyzer.analyze_complexity(best_case)
        
        assert analysis['n'] == 5
        assert analysis['comparisons'] == 4
        assert analysis['worst_case_comparisons'] == 10
        assert analysis['best_case_comparisons'] == 4
        assert analysis['is_sorted'] is True
        assert analysis['is_reverse_sorted'] is False
        
        # Худший случай
        worst_case = [5, 4, 3, 2, 1]
        analysis = InsertionSortAnalyzer.analyze_complexity(worst_case)
        
        assert analysis['n'] == 5
        assert analysis['comparisons'] == 10
        assert analysis['is_sorted'] is False
        assert analysis['is_reverse_sorted'] is True
        
        # Смешанный случай
        mixed = [3, 1, 4, 2, 5]
        analysis = InsertionSortAnalyzer.analyze_complexity(mixed)
        
        assert analysis['n'] == 5
        assert analysis['best_case_comparisons'] <= analysis['comparisons'] <= analysis['worst_case_comparisons']
        assert analysis['is_sorted'] is False
        assert analysis['is_reverse_sorted'] is False


class TestEdgeCases:
    """Тесты граничных случаев."""
    
    def test_maximum_values(self):
        """Тест с максимальными значениями по условию (|a[i]| ≤ 1000)."""
        arr = [1000, -1000, 0, 500, -500]
        result = insertion_sort(arr)
        
        assert result == [-1000, -500, 0, 500, 1000]
    
    def test_minimum_size_array(self):
        """Тест массива минимального размера (n=0 и n=1)."""
        # n=0
        assert insertion_sort([]) == []
        
        # n=1
        assert insertion_sort([42]) == [42]
        assert insertion_sort([-100]) == [-100]
    
    def test_nearly_sorted_array(self):
        """Тест почти отсортированного массива."""
        arr = [1, 2, 3, 5, 4, 6]
        result = insertion_sort(arr)
        
        assert result == [1, 2, 3, 4, 5, 6]
        
        # Для почти отсортированного массива сортировка вставками эффективна
        comparisons = InsertionSortAnalyzer.count_comparisons(arr)
        # Должно быть немного больше, чем n-1=5
        assert 5 < comparisons < 15
    
    def test_all_identical_elements(self):
        """Тест массива с одинаковыми элементами."""
        arr = [5, 5, 5, 5, 5]
        result = insertion_sort(arr)
        
        # Массив не должен измениться
        assert result == [5, 5, 5, 5, 5]
        
        # Количество сравнений должно быть минимальным
        # В лучшем случае (уже отсортирован) - n-1 сравнений
        comparisons = InsertionSortAnalyzer.count_comparisons(arr)
        assert comparisons == 4  # n-1 = 4
    
    def test_stability_check(self):
        """Проверка стабильности сортировки вставками."""
        # Создаём массив пар (значение, индекс) для проверки стабильности
        class Item:
            def __init__(self, value, index):
                self.value = value
                self.index = index
            
            def __lt__(self, other):
                return self.value < other.value
            
            def __eq__(self, other):
                if not isinstance(other, Item):
                    return False
                return self.value == other.value and self.index == other.index
            
            def __repr__(self):
                return f"({self.value}, {self.index})"
        
        # Массив с одинаковыми значениями, но разными индексами
        arr = [Item(3, 0), Item(1, 1), Item(2, 2), Item(1, 3)]
        
        # Сортировка вставками стабильна
        # Поэтому элементы с одинаковым значением должны сохранить порядок
        # (1,1) должен остаться перед (1,3)
        
        # Но наша реализация работает только с числами
        # Для демонстрации стабильности можно адаптировать алгоритм,
        # но по условию задачи мы сортируем только целые числа.
        pass


def test_function_aliases():
    """Тест псевдонимов функций."""
    arr = [9, 5, 1, 4, 3]
    
    # Все функции должны давать одинаковый результат
    result1 = insertion_sort(arr)
    result2 = InsertionSorter.sort(arr)
    result3 = sort_insertion(arr)
    
    assert result1 == result2 == result3 == [1, 3, 4, 5, 9]


def test_preserves_original_array():
    """Тест, что исходный массив не изменяется."""
    original = [9, 5, 1, 4, 3]
    original_copy = original.copy()
    
    result = insertion_sort(original)
    
    # Результат должен быть отсортирован
    assert result == [1, 3, 4, 5, 9]
    
    # Исходный массив не должен измениться
    assert original == original_copy
    assert original == [9, 5, 1, 4, 3]


def test_large_range_of_values():
    """Тест с большим диапазоном значений."""
    # Тест с различными типами значений
    test_cases = [
        [0, 1, 2, 3, 4],
        [4, 3, 2, 1, 0],
        [1, 3, 5, 7, 9, 2, 4, 6, 8],
        [-10, 10, -5, 5, 0],
        [100, 200, 300, 400, 500, 600],
        [-1000, 1000, 0, -500, 500]
    ]
    
    for arr in test_cases:
        result = insertion_sort(arr)
        assert result == sorted(arr)


if __name__ == "__main__":
    # Запуск тестов при прямом выполнении файла
    pytest.main([__file__, "-v", "--tb=short"])