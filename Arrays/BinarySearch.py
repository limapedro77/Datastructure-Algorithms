# Técnica de Binary Search com Two Pointer

array = [0, 2, 3, 5, 8, 12, 62]
array.sort()


def binarySearch(arr, target):
    left = 0
    right = len(arr) 

    while left < right:
        mid = int((left + right) // 2)
        if arr[mid] == target:
            return mid  
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1  

print(binarySearch(array, 12))

# O(n) complexidade computacional
# O(1) complexidade espacial