class QuickSorter:
    """
    Классическая быстрая сортировка (QuickSort) с разными стратегиями выбора опорного элемента.
    
    Реализует несколько вариантов выбора pivot для улучшения производительности
    и избежания худшего случая O(n²).
    """
    
    # Константы для стратегий выбора pivot
    PIVOT_FIRST = "first"
    PIVOT_LAST = "last"
    PIVOT_MIDDLE = "middle"
    PIVOT_MEDIAN_OF_THREE = "median_of_three"
    PIVOT_RANDOM = "random"
    
    @staticmethod
    def sort(arr: list[int], pivot_strategy: str = PIVOT_MEDIAN_OF_THREE) -> list[int]:
        """
        Выполняет быструю сортировку, возвращая новый отсортированный массив.
        
        Args:
            arr: Массив целых чисел для сортировки
            pivot_strategy: Стратегия выбора опорного элемента
                - "first": первый элемент
                - "last": последний элемент
                - "middle": средний элемент
                - "median_of_three": медиана первого, среднего и последнего (по умолчанию)
                - "random": случайный элемент
            
        Returns:
            Новый отсортированный массив
            
        Time Complexity:
            - Средний случай: O(n log n)
            - Худший случай: O(n²) (редко, при неудачном выборе pivot)
        Space Complexity: O(log n) для стека рекурсии
            
        Examples:
            >>> QuickSorter.sort([3, 7, 9, 4, 3, 1, 8, 5])
            [1, 3, 3, 4, 5, 7, 8, 9]
        """
        if len(arr) <= 1:
            return arr.copy()
        
        array = arr.copy()
        QuickSorter._quick_sort(array, 0, len(array) - 1, pivot_strategy)
        return array
    
    @staticmethod
    def sort_inplace(arr: list[int], pivot_strategy: str = PIVOT_MEDIAN_OF_THREE) -> None:
        """
        Сортирует массив на месте с использованием быстрой сортировки.
        
        Args:
            arr: Массив целых чисел для сортировки (изменяется на месте)
            pivot_strategy: Стратегия выбора опорного элемента
        """
        if len(arr) <= 1:
            return
        
        QuickSorter._quick_sort(arr, 0, len(arr) - 1, pivot_strategy)
    
    @staticmethod
    def sort_iterative(arr: list[int], pivot_strategy: str = PIVOT_MEDIAN_OF_THREE) -> list[int]:
        """
        Итеративная (нерекурсивная) быстрая сортировка.
        
        Args:
            arr: Массив целых чисел для сортировки
            pivot_strategy: Стратегия выбора опорного элемента
            
        Returns:
            Новый отсортированный массив
        """
        if len(arr) <= 1:
            return arr.copy()
        
        array = arr.copy()
        stack = [(0, len(array) - 1)]
        
        while stack:
            low, high = stack.pop()
            
            if low < high:
                pivot_index = QuickSorter._partition(array, low, high, pivot_strategy)
                
                # Добавляем подмассивы в стек (сначала больший, затем меньший)
                # для ограничения глубины стека
                left_size = pivot_index - low
                right_size = high - pivot_index
                
                if left_size > right_size:
                    stack.append((low, pivot_index - 1))
                    stack.append((pivot_index + 1, high))
                else:
                    stack.append((pivot_index + 1, high))
                    stack.append((low, pivot_index - 1))
        
        return array
    
    @classmethod
    def _quick_sort(cls, arr: list[int], low: int, high: int, pivot_strategy: str) -> None:
        """Рекурсивная реализация быстрой сортировки."""
        if low < high:
            pivot_index = cls._partition(arr, low, high, pivot_strategy)
            
            cls._quick_sort(arr, low, pivot_index - 1, pivot_strategy)
            cls._quick_sort(arr, pivot_index + 1, high, pivot_strategy)
    
    @staticmethod
    def _partition(arr: list[int], low: int, high: int, pivot_strategy: str) -> int:
        """Разделение массива относительно опорного элемента."""
        # Выбор опорного элемента в зависимости от стратегии
        pivot_index = QuickSorter._choose_pivot(arr, low, high, pivot_strategy)
        
        # Перемещаем опорный элемент в конец
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
        pivot = arr[high]
        
        i = low - 1
        
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        
        # Возвращаем опорный элемент на правильную позицию
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1
    
    @staticmethod
    def _choose_pivot(arr: list[int], low: int, high: int, strategy: str) -> int:
        """Выбирает опорный элемент согласно заданной стратегии."""
        if strategy == QuickSorter.PIVOT_FIRST:
            return low
        elif strategy == QuickSorter.PIVOT_LAST:
            return high
        elif strategy == QuickSorter.PIVOT_MIDDLE:
            return (low + high) // 2
        elif strategy == QuickSorter.PIVOT_MEDIAN_OF_THREE:
            return QuickSorter._median_of_three(arr, low, high)
        elif strategy == QuickSorter.PIVOT_RANDOM:
            import random
            return random.randint(low, high)
        else:
            raise ValueError(f"Неизвестная стратегия выбора pivot: {strategy}")
    
    @staticmethod
    def _median_of_three(arr: list[int], low: int, high: int) -> int:
        """
        Выбирает медиану первого, среднего и последнего элементов.
        
        Возвращает индекс медианного значения.
        """
        mid = (low + high) // 2
        
        # Сортируем три элемента, чтобы найти медиану
        a, b, c = arr[low], arr[mid], arr[high]
        
        if a > b:
            a, b = b, a
            low_idx, mid_idx = mid, low
        else:
            low_idx, mid_idx = low, mid
        
        if b > c:
            b, c = c, b
            mid_idx, high_idx = high, mid_idx
        else:
            high_idx = high
        
        # Возвращаем индекс медианы
        if a > b:
            return low_idx
        else:
            return mid_idx
    
    @staticmethod
    def analyze_pivot_strategies(arr: list[int]) -> dict:
        """
        Анализирует производительность разных стратегий выбора pivot.
        
        Args:
            arr: Массив для тестирования
            
        Returns:
            Словарь с результатами тестирования
        """
        import time
        
        strategies = [
            QuickSorter.PIVOT_FIRST,
            QuickSorter.PIVOT_LAST,
            QuickSorter.PIVOT_MIDDLE,
            QuickSorter.PIVOT_MEDIAN_OF_THREE,
            QuickSorter.PIVOT_RANDOM
        ]
        
        results = {}
        
        for strategy in strategies:
            # Измеряем время
            start_time = time.perf_counter()
            sorted_arr = QuickSorter.sort(arr, strategy)
            end_time = time.perf_counter()
            
            # Проверяем корректность
            is_correct = sorted_arr == sorted(arr)
            
            results[strategy] = {
                'time': end_time - start_time,
                'is_correct': is_correct
            }
        
        return results


# Основные функции для использования
def quick_sort(arr: list[int]) -> list[int]:
    """
    Выполняет быструю сортировку, возвращая новый отсортированный массив.
    
    Args:
        arr: Массив целых чисел для сортировки
        
    Returns:
        Новый отсортированный массив
    """
    return QuickSorter.sort(arr)


def quick_sort_inplace(arr: list[int]) -> None:
    """
    Сортирует массив на месте с использованием быстрой сортировки.
    
    Args:
        arr: Массив целых чисел для сортировки (изменяется на месте)
        
    Returns:
        None
    """
    QuickSorter.sort_inplace(arr)