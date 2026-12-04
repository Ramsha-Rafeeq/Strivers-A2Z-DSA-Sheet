"""
Count number of odd digits in a number
You are given an integer n. You need to return the number of odd digits present in the number.

The number will have no leading zeroes, except when the number is 0 itself.

Example 1:
Input: n = 5

Output: 1

Explanation: 5 is an odd digit.

Example 2:
Input: n = 25

Output: 1

Explanation: The only odd digit in 25 is 5.
"""

n = 0
count = 0
while n > 0:
    last_digit = n % 10
    if last_digit % 2 != 0:
        count += 1
    n //= 10
print(count)
