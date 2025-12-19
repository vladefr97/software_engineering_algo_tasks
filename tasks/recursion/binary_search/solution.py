class BinarySearch:
    """
    Классический бинарный поиск по отсортированному массиву.
    
    Предоставляет методы для поиска элемента в отсортированном массиве
    с временной сложностью O(log n) и памятью O(1).
    """
    
    @staticmethod
    def search(arr: list[int], target: int) -> int:
        """
        Выполняет бинарный поиск целевого значения в отсортированном массиве.
        
        Args:
            arr: Отсортированный по возрастанию массив целых чисел
            target: Целевое значение для поиска
            
        Returns:
            Индекс найденного элемента или -1, если элемент не найден
            
        Time Complexity: O(log n)
        Space Complexity: O(1)
            
        Examples:
            >>> BinarySearch.search([1, 2, 2, 4, 7], 2)
            1
            >>> BinarySearch.search([1, 3, 5], 2)
            -1
        """
        left = 0
        right = len(arr) - 1
        
        while left <= right:
            # Предотвращаем переполнение при больших индексах
            mid = left + (right - left) // 2
            
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
                
        return -1
    
    @staticmethod
    def search_first_occurrence(arr: list[int], target: int) -> int:
        """
        Находит индекс первого вхождения целевого значения.
        
        Args:
            arr: Отсортированный по возрастанию массив
            target: Целевое значение для поиска
            
        Returns:
            Индекс первого вхождения или -1, если элемент не найден
        """
        left = 0
        right = len(arr) - 1
        result = -1
        
        while left <= right:
            mid = left + (right - left) // 2
            
            if arr[mid] == target:
                result = mid
                right = mid - 1  # Продолжаем искать в левой части
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
                
        return result
    
    @staticmethod
    def search_last_occurrence(arr: list[int], target: int) -> int:
        """
        Находит индекс последнего вхождения целевого значения.
        
        Args:
            arr: Отсортированный по возрастанию массив
            target: Целевое значение для поиска
            
        Returns:
            Индекс последнего вхождения или -1, если элемент не найден
        """
        left = 0
        right = len(arr) - 1
        result = -1
        
        while left <= right:
            mid = left + (right - left) // 2
            
            if arr[mid] == target:
                result = mid
                left = mid + 1  # Продолжаем искать в правой части
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
                
        return result
    
    @staticmethod
    def search_range(arr: list[int], target: int) -> tuple[int, int]:
        """
        Находит диапазон индексов, где встречается целевое значение.
        
        Args:
            arr: Отсортированный по возрастанию массив
            target: Целевое значение для поиска
            
        Returns:
            Кортеж (первый_индекс, последний_индекс) или (-1, -1) если не найден
        """
        first = BinarySearch.search_first_occurrence(arr, target)
        if first == -1:
            return (-1, -1)
        
        last = BinarySearch.search_last_occurrence(arr, target)
        return (first, last)


def binary_search(arr: list[int], target: int) -> int:
    """
    Выполняет бинарный поиск целевого значения в отсортированном массиве.
    
    Args:
        arr: Отсортированный по возрастанию массив целых чисел
        target: Целевое значение для поиска
        
    Returns:
        Индекс найденного элемента или -1, если элемент не найден
    """
    return BinarySearch.search(arr, target)