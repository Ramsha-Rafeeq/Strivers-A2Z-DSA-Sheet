# arr = [5, 2, 5, 3, 2, 5, 4, 3]
# freq = {}
# for i in arr:
#     if i in freq:
#         freq[i] += 1
#     else:
#         freq[i] = 1
# print(freq)

# arr = [1, 2, 3, 4, 2]
# n_arr = set(arr)
# if len(arr) == len(n_arr):
#     print(False)
# else:
#     print(True)

# #slow lookup O(n)
# arr = [10, 20, 30, 40, 50]
# target = 30
# for i in arr:
#     if i==target:
#         print(True)
#         break
# #fast lookup O(1)
# n_arr=set(arr)
# for i in n_arr:
#     if i==target:
#         print(True)
#         break


# arr = [1, 2, 2, 3, 4, 4, 5, 5, 5]
# freq = {}
# for i in arr:
#     freq[i] = freq.get(i, 0) + 1
# count = 0
# for i in freq:
#     if freq[i] > 1:
#         count += 1
# print(count)

# arr = [1, 2, 2, 3, 3, 3, 4, 4]
# freq = {}
# for i in arr:
#     freq[i] = freq.get(i, 0) + 1
# mini = float("inf")
# smallest = 0
# for key, val in freq.items():
#     if val < mini:
#         mini = val
#         smallest = key
# print(smallest, mini)

# arr = [1, 2, 2, 3, 3, 3, 4, 4]

# freq = {}

# for i in arr:
#     freq[i] = freq.get(i, 0) + 1

# maxi = float("-inf")
# highest = 0

# for key, val in freq.items():
#     if val > maxi:
#         maxi = val
#         highest = key

# print(highest, maxi)


arr = [4, 5, 1, 2, 1, 4, 5, 3, 6]
freq = {}
for i in arr:
    freq[i] = freq.get(i, 0) + 1
for key, val in freq.items():
    if val == 1:
        print(key)
        break
