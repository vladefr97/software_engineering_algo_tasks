def bubble_sort(arr: list[int]) -> list[list[int]]:
    n = len(arr)
    snapshots = []
    made_swap = False

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                made_swap = True

        if swapped:
            snapshots.append(arr.copy())

    if not made_swap:
        snapshots.append(arr.copy())

    return snapshots