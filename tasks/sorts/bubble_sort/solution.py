def bubble_sort(arr: list[int]) -> list[list[int]]:

    n = len(arr)
    snapshots = []
    a = arr.copy()
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if swapped:
            snapshots.append(a.copy())
        else:
            # Если ни один обмен не произошёл, выводим один раз и завершаем
            if not snapshots:
                snapshots.append(a.copy())
            break
    return snapshots