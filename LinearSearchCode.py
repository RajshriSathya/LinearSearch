def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


# Example
arr = [10, 3, 7, 9, 14, 5]
target = 5

result = linear_search(arr, target)

if result != -1:
    print("Element found at index", result)
else:
    print("Element not found")
