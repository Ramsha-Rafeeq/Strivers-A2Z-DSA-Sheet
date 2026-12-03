# Pattern 1: Square Star Pattern
# ****
# ****
# ****
# ****

"""
n = 4
for i in range(n):
    print("*" * n, end="")
    print()
"""

# Pattern 2: Right-Angled Star Triangle
# *
# **
# ***
# ****
# *****

"""
n = 3
for i in range(1, n + 1):
    for j in range(i):
        print("*", end="")
    print()
"""


# Pattern 3: Increasing Number Triangle
# 1
# 12
# 123
# 1234
# 12345

"""
n = 4
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
"""


# Pattern 4: Repeated Number Triangle
# 1
# 22
# 333
# 4444
# 55555

"""
n = 3
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(i, end="")
    print()
"""


# Pattern 5: Inverted Star Triangle
# *****
# ****
# ***
# **
# *

"""
n = 2
for i in range(n, -1, -1):
    for j in range(i):
        print("*", end="")
    print()
"""


# Pattern 6: Inverted Number Triangle
# 12345
# 1234
# 123
# 12
# 1

"""
n = 4
for i in range(n, -1, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
"""


# Pattern 7: Pyramid Star Pattern
#   *
#  ***
# *****

"""
n = 3
for i in range(n):
    for j in range(n - i - 1):
        print(" ", end="")
    for k in range(2 * i + 1):
        print("*", end="")
    print()
"""


# Pattern 8: Inverted Pyramid Star Pattern
# *****
#  ***
#   *

"""
n = 3
for i in range(n):
    for j in range(i):
        print(" ", end="")
    for k in range(2 * (n - i) - 1):
        print("*", end="")
    print()
"""


# Pattern 9: Half Diamond Star Pattern
# *
# **
# ***
# ****
# ***
# **
# *

"""
n = 4
for i in range(n):
    for j in range(i + 1):
        print("*", end="")
    print()

for i in range(n):
    for j in range(n - i - 1):
        print("*", end="")
    print()
"""


# Pattern 10: Diamond Star Pattern
#   *
#  ***
# *****
#  ***
#   *

"""
n = 4
for i in range(n):
    for j in range(n - i - 1):
        print(" ", end="")
    for k in range(2 * i + 1):
        print("*", end="")
    print()

for i in range(n):
    for j in range(i):
        print(" ", end="")
    for k in range(2 * (n - i) - 1):
        print("*", end="")
    print()
"""


# Pattern 11: Binary Number Triangle
# 1
# 01
# 101
# 0101
# 10101

# n = 5
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         if (i + j) % 2 == 0:
#             print("1", end="")
#         else:
#             print("0", end="")
#     print()


# Pattern 12: Number Crown Pattern
# 1        1
# 12      21
# 123    321
# 1234  4321
# 1234554321

# n = 5
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print(j, end="")
#     for k in range((n - i) * 2):
#         print(" ", end="")
#     for l in range(i, 0, -1):
#         print(l, end="")
#     print()


# Pattern 13: Increasing Number Triangle
# 1
# 2 3
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15

# n = 5
# s = 0
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         s += 1
#         print(s, end=" ")
#     print()


# Pattern 14: Increasing Alphabet Triangle
# A
# AB
# ABC
# ABCD
# ABCDE

# n = 5
# for i in range(0, n):
#     for j in range(0, i + 1):
#         print(chr(ord("A") + j), end="")
#     print()


# Pattern 15: Inverted Alphabet Triangle
# ABCDE
# ABCD
# ABC
# AB
# A

# n = 5
# for i in range(0, n):
#     for j in range(n - i):
#         print(chr(ord("A") + j), end="")
#     print()


# Pattern 16: Repeated Alphabet Triangle
# A
# BB
# CCC
# DDDD
# EEEEE

# n = 5
# for i in range(0, n):
#     for j in range(0, i + 1):
#         print(chr(ord("A") + i), end="")
#     print()


# Pattern 17: Alphabet Hill Pattern
#     A
#    ABA
#   ABCBA
#  ABCDCBA
# ABCDEDCBA

# n = 5
# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
#     for k in range(0, i):
#         print(chr(ord("A") + k), end="")
#     for l in range((i - 2), -1, -1):
#         print(chr((ord("A") + l)), end="")
#     print()


# Pattern 18: Reverse Starting Alphabet Triangle
# E
# D E
# C D E
# B C D E
# A B C D E

# n = 5
# for i in range(1, n + 1):
#     for j in range(n - i, n):
#         print(chr(ord("A") + j), end=" ")
#     print()


# Pattern 19: Symmetric Void Pattern
# **********
# ****  ****
# ***    ***
# **      **
# *        *
# *        *
# **      **
# ***    ***
# ****  ****
# **********

# n = 5
# for i in range(n, 0, -1):
#     for j in range(i):
#         print("*", end="")
#     for k in range((n - i) * 2):
#         print(" ", end="")
#     for l in range(i):
#         print("*", end="")
#     print()

# for i in range(1, n + 1):
#     for j in range(i):
#         print("*", end="")
#     for k in range((n - i) * 2):
#         print(" ", end="")
#     for l in range(i):
#         print("*", end="")
#     print()


# Pattern 20: Symmetric Butterfly Pattern
# *        *
# **      **
# ***    ***
# ****  ****
# **********
# ****  ****
# ***    ***
# **      **
# *        *

# n = 5
# for i in range(1, n + 1):
#     for j in range(i):
#         print("*", end="")
#     for k in range((n - i) * 2):
#         print(" ", end="")
#     for l in range(i):
#         print("*", end="")
#     print()

# for i in range(n - 1, 0, -1):
#     for j in range(i):
#         print("*", end="")
#     for k in range((n - i) * 2):
#         print(" ", end="")
#     for l in range(i):
#         print("*", end="")
#     print()


# Pattern 21: Hollow Square Pattern
# *****
# *   *
# *   *
# *   *
# *****

# n = 5
# for i in range(1, n + 1):
#     for j in range(1, n + 1):
#         if i == 1 or i == n:
#             print("*", end="")
#         elif j == 1 or j == n:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# Pattern 22: Concentric Number Square
# 5 5 5 5 5 5 5 5 5
# 5 4 4 4 4 4 4 4 5
# 5 4 3 3 3 3 3 4 5
# 5 4 3 2 2 2 3 4 5
# 5 4 3 2 1 2 3 4 5
# 5 4 3 2 2 2 3 4 5
# 5 4 3 3 3 3 3 4 5
# 5 4 4 4 4 4 4 4 5
# 5 5 5 5 5 5 5 5 5

# n = 5
# for i in range(2 * n - 1):
#     for j in range(2 * n - 1):
#         print(n - min(i, j, 2 * n - 2 - i, 2 * n - 2 - j), end=" ")
#     print()
