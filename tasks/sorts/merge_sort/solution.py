class MergeSorter:
    """
    Классическая сортировка слиянием с использованием дополнительной памяти O(n).
    
    Реализует как рекурсивный (top-down), так и итеративный (bottom-up) подходы.
    Все методы сохраняют стабильность сортировки.
    """
    
    @staticmethod
    def sort(arr: list[int]) -> list[int]:
        """
        Сортирует массив слиянием, возвращая новый отсортированный массив.
        
        Args:
            arr: Массив целых чисел для сортировки
            
        Returns:
            Новый отсортированный массив
            
        Time Complexity: O(n log n)
        Space Complexity: O(n)
            
        Examples:
            >>> MergeSorter.sort([4, 5, 3, 0, 1, 2])
            [0, 1, 2, 3, 4, 5]
        """
        if len(arr) <= 1:
            return arr.copy()
            
        # Рекурсивная сортировка
        return MergeSorter._sort_recursive(arr, 0, len(arr) - 1)
    
    @staticmethod
    def sort_inplace(arr: list[int]) -> None:
        """
        Сортирует массив слиянием на месте.
        
        Args:
            arr: Массив целых чисел для сортировки (изменяется на месте)
            
        Returns:
            None
        """
        if len(arr) <= 1:
            return
            
        # Вспомогательный массив для слияния
        temp = [0] * len(arr)
        MergeSorter._sort_recursive_inplace(arr, 0, len(arr) - 1, temp)
    
    @staticmethod
    def sort_iterative(arr: list[int]) -> list[int]:
        """
        Итеративная (bottom-up) сортировка слиянием.
        
        Args:
            arr: Массив целых чисел для сортировки
            
        Returns:
            Новый отсортированный массив
        """
        if len(arr) <= 1:
            return arr.copy()
            
        n = len(arr)
        result = arr.copy()
        temp = [0] * n
        
        # Размер слияемого блока увеличивается в 2 раза на каждой итерации
        width = 1
        while width < n:
            for i in range(0, n, 2 * width):
                left = i
                mid = min(i + width, n)
                right = min(i + 2 * width, n)
                
                MergeSorter._merge_iterative(result, left, mid, right, temp)
            
            # Меняем местами result и temp для следующей итерации
            result, temp = temp, result
            width *= 2
            
        return result
    
    @staticmethod
    def sort_subarray(arr: list[int], left: int, right: int) -> list[int]:
        """
        Сортирует подмассив [left, right] включительно.
        
        Args:
            arr: Исходный массив
            left: Левая граница подмассива (включительно)
            right: Правая граница подмассива (включительно)
            
        Returns:
            Новый отсортированный подмассив
        """
        if left > right:
            return []
        if left == right:
            return [arr[left]]
            
        # Создаём подмассив
        subarray = arr[left:right + 1]
        return MergeSorter.sort(subarray)
    
    @classmethod
    def _sort_recursive(cls, arr: list[int], left: int, right: int) -> list[int]:
        """Рекурсивная сортировка слиянием."""
        if left == right:
            return [arr[left]]
            
        mid = left + (right - left) // 2
        
        left_sorted = cls._sort_recursive(arr, left, mid)
        right_sorted = cls._sort_recursive(arr, mid + 1, right)
        
        return cls._merge(left_sorted, right_sorted)
    
    @classmethod
    def _sort_recursive_inplace(cls, arr: list[int], left: int, right: int, temp: list[int]) -> None:
        """Рекурсивная сортировка слиянием на месте."""
        if left >= right:
            return
            
        mid = left + (right - left) // 2
        
        # Рекурсивно сортируем левую и правую части
        cls._sort_recursive_inplace(arr, left, mid, temp)
        cls._sort_recursive_inplace(arr, mid + 1, right, temp)
        
        # Сливаем отсортированные части
        cls._merge_inplace(arr, left, mid, right, temp)
    
    @staticmethod
    def _merge(left_arr: list[int], right_arr: list[int]) -> list[int]:
        """Слияние двух отсортированных массивов в один."""
        result = []
        i = j = 0
        
        while i < len(left_arr) and j < len(right_arr):
            if left_arr[i] <= right_arr[j]:
                result.append(left_arr[i])
                i += 1
            else:
                result.append(right_arr[j])
                j += 1
        
        # Добавляем оставшиеся элементы
        result.extend(left_arr[i:])
        result.extend(right_arr[j:])
        
        return result
    
    @staticmethod
    def _merge_inplace(arr: list[int], left: int, mid: int, right: int, temp: list[int]) -> None:
        """Слияние двух отсортированных частей массива на месте."""
        # Копируем обе части во временный массив
        for i in range(left, right + 1):
            temp[i] = arr[i]
        
        i = left
        j = mid + 1
        k = left
        
        # Сливаем обратно в оригинальный массив
        while i <= mid and j <= right:
            if temp[i] <= temp[j]:
                arr[k] = temp[i]
                i += 1
            else:
                arr[k] = temp[j]
                j += 1
            k += 1
        
        # Копируем оставшиеся элементы левой части
        while i <= mid:
            arr[k] = temp[i]
            i += 1
            k += 1
        
        # Правую часть копировать не нужно, так как она уже на месте
        # (если j <= right, то эти элементы уже в правильных позициях)
    
    @staticmethod
    def _merge_iterative(arr: list[int], left: int, mid: int, right: int, temp: list[int]) -> None:
        """Слияние для итеративного алгоритма."""
        i = left
        j = mid
        k = left
        
        while i < mid and j < right:
            if arr[i] <= arr[j]:
                temp[k] = arr[i]
                i += 1
            else:
                temp[k] = arr[j]
                j += 1
            k += 1
        
        while i < mid:
            temp[k] = arr[i]
            i += 1
            k += 1
        
        while j < right:
            temp[k] = arr[j]
            j += 1
            k += 1


# Основные функции для использования
def merge_sort(arr: list[int]) -> list[int]:
    """
    Сортирует массив слиянием, возвращая новый отсортированный массив.
    
    Args:
        arr: Массив целых чисел для сортировки
        
    Returns:
        Новый отсортированный массив
    """
    return MergeSorter.sort(arr)


def merge_sort_inplace(arr: list[int]) -> None:
    """
    Сортирует массив слиянием на месте.
    
    Args:
        arr: Массив целых чисел для сортировки (изменяется на месте)
        
    Returns:
        None
    """
    MergeSorter.sort_inplace(arr)