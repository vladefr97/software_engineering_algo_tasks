class InsertionSorter:
    """
    Классическая сортировка вставками.
    
    Предоставляет методы для сортировки массива целых чисел по возрастанию
    с временной сложностью O(n²) в худшем случае и O(n) в лучшем.
    """
    
    @staticmethod
    def sort(arr: list[int]) -> list[int]:
        """
        Выполняет сортировку вставками.
        
        Args:
            arr: Массив целых чисел для сортировки
            
        Returns:
            Новый отсортированный массив
            
        Time Complexity:
            - Лучший случай (уже отсортирован): O(n)
            - Средний и худший случай: O(n²)
        Space Complexity: O(n) для нового массива, O(1) дополнительной памяти
            
        Examples:
            >>> InsertionSorter.sort([9, 5, 1, 4, 3])
            [1, 3, 4, 5, 9]
            >>> InsertionSorter.sort([])
            []
        """
        # Создаём копию, чтобы не изменять исходный массив
        array = arr.copy()
        n = len(array)
        
        # Проходим по массиву, начиная со второго элемента
        for i in range(1, n):
            # Текущий элемент, который нужно вставить в отсортированную часть
            key = array[i]
            j = i - 1
            
            # Сдвигаем элементы отсортированной части вправо,
            # пока не найдём правильную позицию для key
            while j >= 0 and array[j] > key:
                array[j + 1] = array[j]
                j -= 1
            
            # Вставляем key на правильную позицию
            array[j + 1] = key
            
        return array
    
    @staticmethod
    def sort_inplace(arr: list[int]) -> None:
        """
        Сортирует массив in-place (изменяет исходный массив).
        
        Args:
            arr: Массив целых чисел для сортировки
            
        Returns:
            None (сортирует переданный массив)
        """
        n = len(arr)
        
        for i in range(1, n):
            key = arr[i]
            j = i - 1
            
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            
            arr[j + 1] = key
    
    @staticmethod
    def sort_with_visualization(arr: list[int]) -> list[list[int]]:
        """
        Сортирует массив и возвращает промежуточные состояния.
        
        Args:
            arr: Массив целых чисел для сортировки
            
        Returns:
            Список состояний массива после каждой вставки
        """
        array = arr.copy()
        n = len(array)
        states = [array.copy()]  # Начальное состояние
        
        for i in range(1, n):
            key = array[i]
            j = i - 1
            
            while j >= 0 and array[j] > key:
                array[j + 1] = array[j]
                j -= 1
            
            array[j + 1] = key
            
            # Сохраняем состояние после каждой вставки
            states.append(array.copy())
            
        return states


class InsertionSortAnalyzer:
    """Анализатор для сортировки вставками."""
    
    @staticmethod
    def count_comparisons(arr: list[int]) -> int:
        """
        Подсчитывает количество сравнений при сортировке вставками.
        
        Args:
            arr: Массив целых чисел
            
        Returns:
            Количество сравнений, необходимых для сортировки
        """
        array = arr.copy()
        n = len(array)
        comparisons = 0
        
        for i in range(1, n):
            key = array[i]
            j = i - 1
            
            while j >= 0:
                comparisons += 1
                if array[j] > key:
                    array[j + 1] = array[j]
                    j -= 1
                else:
                    break
            
            array[j + 1] = key
            
        return comparisons
    
    @staticmethod
    def analyze_complexity(arr: list[int]) -> dict:
        """
        Анализирует сложность сортировки для данного массива.
        
        Args:
            arr: Массив целых чисел
            
        Returns:
            Словарь с информацией о сложности
        """
        n = len(arr)
        comparisons = InsertionSortAnalyzer.count_comparisons(arr)
        
        return {
            'n': n,
            'comparisons': comparisons,
            'worst_case_comparisons': n * (n - 1) // 2,
            'best_case_comparisons': n - 1,
            'is_sorted': comparisons == n - 1,  # Лучший случай
            'is_reverse_sorted': comparisons == n * (n - 1) // 2  # Худший случай
        }


def insertion_sort(arr: list[int]) -> list[int]:
    """
    Выполняет сортировку вставками.
    
    Args:
        arr: Массив целых чисел для сортировки
        
    Returns:
        Новый отсортированный массив
    """
    return InsertionSorter.sort(arr)


# Дополнительные функции для удобства
def sort_insertion(arr: list[int]) -> list[int]:
    """Альтернативное имя для функции сортировки вставками."""
    return InsertionSorter.sort(arr)