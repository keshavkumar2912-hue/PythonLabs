#linear search algorithm
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = 5

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

result = linear_search(arr, target)
print(result)