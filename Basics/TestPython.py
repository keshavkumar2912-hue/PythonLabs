from array import array

arr = array('i', [1, 2, 3, 4, 5])
arr1 = arr.tolist()
arr.reverse()
arr[2] = 10
print(arr)
print(type(arr))
print(arr1)
print(type(arr1))
for value in arr:
    print(value)
    print(type(value))
