# Bubble Sort Function
def bubble_sort(arr):

    n = len(arr)

    # Repeat the sorting process
    for i in range(n):

        # Compare adjacent elements
        for j in range(n-i-1):

            # Swap if first element is greater
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


# Binary Search Function
def binary(arr, target):
    left = 0
    right = len(arr)-1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            left = mid + 1

        else:
            right = mid - 1
    return -1


# Accept array elements from user
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)


# Perform Bubble Sort
print("Original Array:", arr)

arr = bubble_sort(arr)

print("Sorted Array:", arr)


# Search an element
target = int(input("Enter element to search: "))

result = binary(arr, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")