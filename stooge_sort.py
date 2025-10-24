# Filename: stooge_sort.py

def stooge_sort(arr: list[int], start: int = 0, end: int = -1):
    """
    Sorts a list using the recursive Stooge Sort algorithm.
    """
    if end == -1:
        end = len(arr) - 1

    if start >= end:
        return

    # If the first element is larger than the last, swap them.
    if arr[start] > arr[end]:
        arr[start], arr[end] = arr[end], arr[start]

    # If there are more than 2 elements in the list.
    if (end - start + 1) > 2:
        # 1. Recursively sort the first two-thirds of the list.
        third = (end - start + 1) // 3
        stooge_sort(arr, start, end - third)

        # 2. Recursively sort the last two-thirds of the list.
        stooge_sort(arr, start + third, end)

        # 3. Recursively sort the first two-thirds again to fix any messes.
        stooge_sort(arr, start, end - third)
    
    return arr

# --- Example Usage ---
my_list = [2, 4, 1, 9, 5, 3, 8]
print(f"Original: {my_list}")

sorted_list = stooge_sort(my_list)
print(f"Sorted:   {sorted_list}")

another_list = [34, 2, 12, 5, 1, 89, 54]
print(f"\nOriginal: {another_list}")
stooge_sort(another_list) # The function sorts in-place
print(f"Sorted:   {another_list}")
