# Initialize counters
partition = 0
merge_count = 0

def merge_sort(arr):
    global partition, merge_count

    if len(arr) <= 1:
        return arr

    # Divide array into two parts
    mid = len(arr) // 2

    partition += 1

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    merge_count += 1

    return merge(left, right)


# Merge Function
def merge(left, right):
    result = []
    i = 0
    j = 0

    # Compare and merge elements
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1

    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Given Array
data = [28, 17, 44, 5, 10, 81, 11]

print("Original Array:", data)
print("Sorted Array:", merge_sort(data))

print("Total Divisions:", partition)
print("Total Merging Operations:", merge_count)








































# # Merge Sort Function
# def merge_sort(arr):

#     # Base condition
#     if len(arr) <= 1:
#         return arr

#     # Divide array into two parts
#     mid = len(arr) // 2

#     left = arr[:mid]
#     right = arr[mid:]

#     # Recursively divide both parts
#     left = merge_sort(left)
#     right = merge_sort(right)

#     # Merge sorted parts
#     return merge(left, right)


# # Merge Function
# def merge(left, right):

#     result = []
#     i = 0
#     j = 0

#     # Compare elements from both arrays
#     while i < len(left) and j < len(right):

#         if left[i] < right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1

#     # Add remaining elements
#     result.extend(left[i:])
#     result.extend(right[j:])

#     return result


# # Main Program
# arr = [28, 17, 44, 5, 10, 81, 11]

# print("Original Array:", arr)

# sorted_arr = merge_sort(arr)

# print("Sorted Array:", sorted_arr)