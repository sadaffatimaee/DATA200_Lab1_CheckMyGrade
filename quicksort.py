def quick_sort(arr):
    if len(arr) <= 1: 
        return arr
    else:
        pivot = arr[len(arr) // 2] #in this case, the middle element is chosesn as the pivot 
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return quick_sort(left) + middle + quick_sort(right)

arr = [23, 6, 4, -1, 0, 12, 8, 3, 1]
sorted_arr = quick_sort(arr)
print("Original array:", arr)
print("Sorted array:", sorted_arr)
