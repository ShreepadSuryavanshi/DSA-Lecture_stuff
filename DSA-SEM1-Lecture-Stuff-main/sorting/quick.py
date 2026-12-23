# def quicksort(arr):

#     if len(arr) <= 1:
#         return arr

#     pivot = arr[0]

#     left = []
#     right = []

#     for i in range(1, len(arr)):
#         if arr[i] <= pivot:
#             left.append(arr[i])
#         else: # arr[i] > pivot:
#             right.append(arr[i])

#     return quicksort(left) + [pivot] + quicksort(right)


# # Accept array elements
# n = int(input("Enter number of elements: "))

# arr = []

# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)

# print("Original Array:", arr)

# result = quicksort(arr)

# print("Sorted Array:", result)


# Quick Sort with Partition and Swap Count

partitions = 0
swaps = 0

def quicksort(arr, low, high):

    global partitions, swaps

    if low < high:

        # Count partition
        partitions += 1

        pivot = arr[low]

        i = low + 1
        j = high

        while i <= j:

            while i <= high and arr[i] <= pivot:
                i += 1

            while arr[j] > pivot:
                j -= 1

            if i < j:
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1

        # Place pivot in correct position
        arr[low], arr[j] = arr[j], arr[low]
        swaps += 1

        # Sort left and right parts
        quicksort(arr, low, j - 1)
        quicksort(arr, j + 1, high)


# Accept array elements
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)

quicksort(arr, 0, n - 1)

print("Sorted Array:", arr)
print("Number of Partitions:", partitions)
print("Number of Swaps:", swaps)
