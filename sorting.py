from typing import List

# Two loops.
# First iterating over the range of array.
# Second over the second to last element minus iterator of first loop.
# Inside second loop compare current element and next. If next is smaller swap elements.
# If no elements were swap there can be early exit.
def bubble_sort(arr: List[int]):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break


# Two loops.
# First loop iterates over all elements apart from first.
# Before second loop save value of current element in first loop.
# Set iterator for second loop to value previous to first.
# Second loop iterates over if second iterator is in range and if current element for second loop is larger than saved value.
# Every iteration of second loop assign stored value current element and decrease iterator.
# After second loop has finished assign saved value to element at next place of second iterator.
def insertion_sort(arr: List[int]):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


# Two loops.
# First loop iterates over all elements in array.
# Save current index.
# Second loop iterates over range from first iterator (first iterator not included).
# If value at saved index is larger than value at current index assign current index to saved one.
# After second loop swap element values between saved index and first loop current index.
def selection_sort(arr: List[int]):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]


def merge_sort(arr: List[int]): #not stable, equal elements does not preserve original order
    if len(arr) < 2:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged += left[i:]
    merged += right[j:]
    return merged


# Select pivot
# Split array into halves based on pivot.
# Elements smaller or equal to pivot to one array and larger to second.
# Perform the same operation for both halves until only one element remains in each half.
def quick_sort(arr: List[int]): #not stable
    if len(arr) < 2:
        return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)


def heap_sort(arr: List[int]): # not stable
    return


def binary_search(self, arr: List[int], target: int) -> bool:
    begin, end = 0, len(arr) - 1
    while begin < end:
        mid = (begin + end) // 2
        if target == arr[mid]:
            return True
        elif arr[mid] < target:
            begin = mid
        else:
            end = mid
    return False