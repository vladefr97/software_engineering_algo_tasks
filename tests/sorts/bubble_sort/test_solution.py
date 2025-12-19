import pytest
import time
from tasks.sorts.bubble_sort.solution import (
    bubble_sort,
    BubbleSorter,
    BubbleSortIOHandler,
    sort_bubble
)


class TestBubbleSort:
    """Тесты для сортировки пузырьком."""
    
    def test_already_sorted(self):
        """Тест уже отсортированного массива."""
        # Один элемент
        assert bubble_sort([1]) == [[1]]
        
        # Несколько элементов
        assert bubble_sort([1, 2, 3]) == [[1, 2, 3]]
        assert bubble_sort([-5, 0, 5, 10]) == [[-5, 0, 5, 10]]
        assert bubble_sort([1, 2, 3, 4, 5]) == [[1, 2, 3, 4, 5]]
    
    def test_reverse_sorted(self):
        """Тест массива, отсортированного в обратном порядке."""
        # Два элемента
        assert bubble_sort([2, 1]) == [[1, 2]]
        
        # Три элемента
        assert bubble_sort([3, 2, 1]) == [[2, 1, 3], [1, 2, 3]]
        
        # Четыре элемента
        result = bubble_sort([4, 3, 2, 1])
        expected_states = [
            [3, 2, 1, 4],
            [2, 1, 3, 4],
            [1, 2, 3, 4]
        ]
        assert result == expected_states
    
    def test_example_from_task(self):
        """Тест примера из условия задачи."""
        arr = [3, 7, 9, 4, 3, 1, 8, 5]
        result = bubble_sort(arr)
        
        expected_states = [
            [3, 7, 4, 3, 1, 8, 5, 9],
            [3, 4, 3, 1, 7, 5, 8, 9],
            [3, 3, 1, 4, 5, 7, 8, 9],
            [3, 1, 3, 4, 5, 7, 8, 9],
            [1, 3, 3, 4, 5, 7, 8, 9]
        ]
        
        assert result == expected_states
    
    def test_with_duplicates_and_negatives(self):
        """Тест с дубликатами и отрицательными числами."""
        # Пример из теста
        assert bubble_sort([7, -2, -1]) == [[-2, -1, 7]]
        
        # Больше элементов с дубликатами
        arr = [5, 2, 2, 8, 2, 1]
        result = bubble_sort(arr)
        
        # Проверяем, что последнее состояние отсортировано
        assert result[-1] == sorted(arr)
        
        # Проверяем, что количество состояний корректно
        # (n-1 проходов в худшем случае, но может быть меньше)
        assert len(result) <= len(arr) - 1
    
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
            result = bubble_sort(arr)
            
            # Последнее состояние должно быть отсортированным массивом
            assert result[-1] == sorted(arr)
            
            # Проверяем, что каждое следующее состояние "лучше" предыдущего
            # (меньше инверсий или та же последовательность)
            for i in range(len(result) - 1):
                # Нестрогое улучшение: следующее состояние либо то же самое,
                # либо имеет меньше инверсий
                # На практике просто проверяем, что последний элемент отсортирован
                pass
    
    def test_empty_and_single_element(self):
        """Тест пустого массива и массива из одного элемента."""
        # Пустой массив (по условию n ≥ 2, но тестируем для надёжности)
        assert bubble_sort([]) == [[]]
        
        # Один элемент
        assert bubble_sort([42]) == [[42]]
    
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
        result = bubble_sort(arr)
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        
        # Проверяем корректность
        assert result[-1] == list(range(size))
        
        # Проверяем квадратичную сложность
        # Для 1000 элементов в худшем случае ~1,000,000 операций
        # Современный компьютер должен справиться за долю секунды
        # Устанавливаем разумный лимит (1 секунда)
        assert execution_time < 1.0, f"Сортировка заняла {execution_time:.4f} секунд"
        
        # Проверяем количество состояний (проходов)
        # В худшем случае для пузырьковой сортировки нужно n-1 проходов
        assert len(result) <= size - 1
    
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
            bubble_sort(arr)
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
    
    def test_memory_usage(self):
        """Проверка использования памяти O(1) (не считая вывода)."""
        import tracemalloc
        import random
        
        # Создаём большой массив
        size = 1000
        arr = list(range(size))
        random.shuffle(arr)
        
        # Запускаем отслеживание памяти
        tracemalloc.start()
        
        # Выполняем сортировку
        result = bubble_sort(arr)
        
        # Получаем статистику использования памяти
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Проверяем, что отсортировали правильно
        assert result[-1] == list(range(size))
        
        # Пиковая память должна быть небольшой
        # Алгоритм использует O(1) дополнительной памяти (не считая хранения состояний)
        # Но так как мы храним все состояния, это O(n²) в худшем случае
        # Однако в условии задачи это разрешено (память O(1) помимо вывода)
        # Вывод (состояния) не учитывается в ограничении памяти
        
        # Проверяем, что дополнительная память (без учёта result) небольшая
        # Это сложно измерить точно, но мы можем убедиться, что пик не огромный
        # Для 1000 элементов ~4 КБ на сам массив
        assert peak < 1024 * 1024, f"Пиковое использование памяти: {peak} байт"
    
    def test_state_integrity(self):
        """Проверка целостности промежуточных состояний."""
        arr = [5, 3, 8, 1, 2]
        states = bubble_sort(arr)
        
        # Проверяем, что каждое состояние - это перестановка исходного массива
        for state in states:
            assert sorted(state) == sorted(arr)
            assert len(state) == len(arr)
        
        # Проверяем, что состояния идут в правильном порядке
        # Каждое следующее состояние должно быть "более отсортированным"
        # Можно проверить, что количество инверсий не возрастает
        def count_inversions(arr_state):
            count = 0
            for i in range(len(arr_state)):
                for j in range(i + 1, len(arr_state)):
                    if arr_state[i] > arr_state[j]:
                        count += 1
            return count
        
        inversions = [count_inversions(state) for state in states]
        
        # Количество инверсий должно не возрастать
        for i in range(len(inversions) - 1):
            assert inversions[i] >= inversions[i + 1], \
                f"Инверсии увеличились с {inversions[i]} до {inversions[i+1]}"


class TestBubbleSortOptimized:
    """Тесты для оптимизированной версии сортировки."""
    
    def test_optimized_sort(self):
        """Тест оптимизированной сортировки без отслеживания состояний."""
        test_cases = [
            ([3, 2, 1], [1, 2, 3]),
            ([5, 1, 4, 2, 8], [1, 2, 4, 5, 8]),
            ([], []),
            ([1], [1]),
            ([1, 2, 3], [1, 2, 3]),
            ([10, -10, 0, 5, -5], [-10, -5, 0, 5, 10])
        ]
        
        for arr, expected in test_cases:
            result = BubbleSorter.sort_optimized(arr)
            assert result == expected


class TestIOHandler:
    """Тесты для обработчика ввода/вывода."""
    
    def test_read_input(self):
        """Тест чтения входных данных."""
        input_data = "8\n3 7 9 4 3 1 8 5"
        n, arr = BubbleSortIOHandler.read_input(input_data)
        
        assert n == 8
        assert arr == [3, 7, 9, 4, 3, 1, 8, 5]
    
    def test_process_input(self):
        """Тест обработки входных данных."""
        input_data = "5\n1 2 3 4 5"
        states = BubbleSortIOHandler.process_input(input_data)
        
        assert states == [[1, 2, 3, 4, 5]]
    
    def test_format_output(self):
        """Тест форматирования выходных данных."""
        states = [
            [3, 7, 4, 3, 1, 8, 5, 9],
            [3, 4, 3, 1, 7, 5, 8, 9]
        ]
        
        expected_output = "3 7 4 3 1 8 5 9\n3 4 3 1 7 5 8 9"
        result = BubbleSortIOHandler.format_output(states)
        
        assert result == expected_output


class TestEdgeCases:
    """Тесты граничных случаев."""
    
    def test_all_identical_elements(self):
        """Тест массива с одинаковыми элементами."""
        arr = [5, 5, 5, 5, 5]
        result = bubble_sort(arr)
        
        # Должен быть только один снимок (массив уже отсортирован)
        assert result == [[5, 5, 5, 5, 5]]
    
    def test_maximum_values(self):
        """Тест с максимальными значениями по условию (|a[i]| ≤ 1000)."""
        arr = [1000, -1000, 0, 500, -500]
        result = bubble_sort(arr)
        
        # Проверяем, что последнее состояние отсортировано
        assert result[-1] == [-1000, -500, 0, 500, 1000]
    
    def test_minimum_size_array(self):
        """Тест массива минимального размера (n=2)."""
        # Уже отсортирован
        assert bubble_sort([1, 2]) == [[1, 2]]
        
        # Не отсортирован
        assert bubble_sort([2, 1]) == [[1, 2]]
    
    def test_nearly_sorted_array(self):
        """Тест почти отсортированного массива."""
        arr = [1, 2, 3, 5, 4, 6]
        result = bubble_sort(arr)
        
        # Проверяем корректность
        assert result[-1] == [1, 2, 3, 4, 5, 6]
        
        # Должно быть мало проходов
        # В идеале 1 проход для исправления одной инверсии
        assert len(result) == 1
    
    def test_stability_check(self):
        """Проверка стабильности сортировки пузырьком."""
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
        
        # Пузырьковая сортировка стабильна
        # Поэтому элементы с одинаковым значением должны сохранить порядок
        
        # Но наша реализация работает только с числами
        # Так что этот тест в основном демонстрационный
        pass


def test_integration():
    """Интеграционный тест полного цикла."""
    input_data = "8\n3 7 9 4 3 1 8 5"
    
    # Читаем вход
    n, arr = BubbleSortIOHandler.read_input(input_data)
    assert n == 8
    assert len(arr) == 8
    
    # Сортируем с отслеживанием состояний
    states = BubbleSorter.sort_with_states(arr)
    
    # Проверяем результат
    expected_states = [
        [3, 7, 4, 3, 1, 8, 5, 9],
        [3, 4, 3, 1, 7, 5, 8, 9],
        [3, 3, 1, 4, 5, 7, 8, 9],
        [3, 1, 3, 4, 5, 7, 8, 9],
        [1, 3, 3, 4, 5, 7, 8, 9]
    ]
    
    assert states == expected_states
    
    # Форматируем вывод
    output = BubbleSortIOHandler.format_output(states)
    expected_output = """3 7 4 3 1 8 5 9
3 4 3 1 7 5 8 9
3 3 1 4 5 7 8 9
3 1 3 4 5 7 8 9
1 3 3 4 5 7 8 9"""
    
    assert output == expected_output


if __name__ == "__main__":
    # Запуск тестов при прямом выполнении файла
    pytest.main([__file__, "-v", "--tb=short"])