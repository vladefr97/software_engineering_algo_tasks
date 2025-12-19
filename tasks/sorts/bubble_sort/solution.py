class BubbleSorter:
    """
    Классическая сортировка пузырьком с отслеживанием промежуточных состояний.
    
    Предоставляет методы для сортировки массива с выводом состояний
    после каждого прохода, в котором происходили обмены.
    """
    
    @staticmethod
    def sort_with_states(arr: list[int]) -> list[list[int]]:
        """
        Выполняет сортировку пузырьком и возвращает промежуточные состояния.
        
        Args:
            arr: Массив целых чисел для сортировки
            
        Returns:
            Список состояний массива после каждого прохода с обменами
            
        Time Complexity: O(n²)
        Space Complexity: O(1) дополнительной памяти (не считая вывода)
            
        Examples:
            >>> BubbleSorter.sort_with_states([3, 7, 9, 4, 3, 1, 8, 5])
            [[3, 7, 4, 3, 1, 8, 5, 9], [3, 4, 3, 1, 7, 5, 8, 9], [3, 3, 1, 4, 5, 7, 8, 9], [3, 1, 3, 4, 5, 7, 8, 9], [1, 3, 3, 4, 5, 7, 8, 9]]
        """
        # Создаём копию, чтобы не изменять исходный массив
        array = arr.copy()
        n = len(array)
        states = []
        
        # Флаг для оптимизации: если проход без обменов, массив отсортирован
        swapped = True
        pass_num = 0
        
        # Продолжаем, пока есть обмены
        while swapped:
            swapped = False
            
            # Один проход пузырьковой сортировки
            for i in range(n - 1 - pass_num):
                if array[i] > array[i + 1]:
                    # Обмен элементов
                    array[i], array[i + 1] = array[i + 1], array[i]
                    swapped = True
            
            # Если были обмены, добавляем текущее состояние
            if swapped:
                states.append(array.copy())
            
            # Увеличиваем счётчик пройденных элементов
            pass_num += 1
        
        # Если массив уже был отсортирован (не было обменов в первом проходе)
        # или состоит из одного элемента, возвращаем исходное состояние
        if not states:
            states.append(arr.copy())
            
        return states
    
    @staticmethod
    def sort_optimized(arr: list[int]) -> list[int]:
        """
        Оптимизированная сортировка пузырьком без отслеживания состояний.
        
        Args:
            arr: Массив целых чисел для сортировки
            
        Returns:
            Отсортированный массив
        """
        array = arr.copy()
        n = len(array)
        
        for i in range(n - 1):
            swapped = False
            for j in range(n - 1 - i):
                if array[j] > array[j + 1]:
                    array[j], array[j + 1] = array[j + 1], array[j]
                    swapped = True
            
            # Если обменов не было, массив уже отсортирован
            if not swapped:
                break
                
        return array


class BubbleSortIOHandler:
    """Обработчик ввода/вывода для задачи сортировки пузырьком."""
    
    @staticmethod
    def read_input(input_data: str) -> tuple[int, list[int]]:
        """
        Читает входные данные в формате задачи.
        
        Args:
            input_data: Строка с входными данными
            
        Returns:
            Кортеж (n, массив)
        """
        lines = input_data.strip().split('\n')
        n = int(lines[0].strip())
        arr = list(map(int, lines[1].strip().split()))
        return n, arr
    
    @staticmethod
    def process_input(input_data: str) -> list[list[int]]:
        """
        Обрабатывает входные данные и возвращает состояния.
        
        Args:
            input_data: Строка с входными данными
            
        Returns:
            Список состояний после каждого прохода с обменами
        """
        n, arr = BubbleSortIOHandler.read_input(input_data)
        return BubbleSorter.sort_with_states(arr)
    
    @staticmethod
    def format_output(states: list[list[int]]) -> str:
        """
        Форматирует выходные данные для вывода.
        
        Args:
            states: Список состояний массива
            
        Returns:
            Отформатированная строка для вывода
        """
        return '\n'.join(' '.join(map(str, state)) for state in states)


def bubble_sort(arr: list[int]) -> list[list[int]]:
    """
    Возвращает снимки массива после каждого прохода с обменами.
    
    Args:
        arr: Массив целых чисел
        
    Returns:
        Список состояний массива после каждого прохода с обменами.
        Если обменов не было ни разу, возвращает один снимок исходного массива.
    """
    return BubbleSorter.sort_with_states(arr)


# Функции для удобства использования
def sort_bubble(arr: list[int]) -> list[int]:
    """Выполняет сортировку пузырьком и возвращает отсортированный массив."""
    return BubbleSorter.sort_optimized(arr)