# Sorting Basics


def bubble_sort(arr):
    result = list(arr)
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result
