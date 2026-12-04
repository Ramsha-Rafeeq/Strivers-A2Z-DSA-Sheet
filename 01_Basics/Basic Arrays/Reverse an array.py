# Reverse an array


# Given an array arr of n elements. The task is to reverse the given array. The reversal of array should be inplace.

# Example 1:
# Input: n=5, arr = [1,2,3,4,5]

# Output: [5,4,3,2,1]

# Explanation: The reverse of the array [1,2,3,4,5] is [5,4,3,2,1]

# Example 2:
# Input: n=6, arr = [1,2,1,1,5,1]

# Output: [1,5,1,1,2,1]

# Explanation: The reverse of the array [1,2,1,1,5,1] is [1,5,1,1,2,1].

n = 5
arr = [1, 2, 3, 4, 5]
# arr.reverse()
# print(arr)
# arr[:] = arr[::-1]
# print(arr)
# print(arr[::-1])

i = 0
j = n - 1
while i < j:
    arr[i], arr[j] = arr[j], arr[i]
    i += 1
    j -= 1
print(arr)
