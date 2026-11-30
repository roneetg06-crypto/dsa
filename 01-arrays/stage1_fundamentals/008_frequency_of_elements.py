"""
Problem : Find the Frequency of Each Element
Pattern : Hash Map

Approach (apne shabdon mein):
  1. Create the Dictionary data type and iterate the list.
  2. If value is present +1 or not assinged to 1.

Time  : O(N)
Space : O(N)
"""


def frequency(nums):
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    return freq



if __name__ == "__main__":
    assert frequency([1, 2, 2, 3, 1, 1]) == {1: 3, 2: 2, 3: 1}
    assert frequency([5, 5, 5]) == {5: 3}
    assert frequency([1, 2, 3, 4]) == {1: 1, 2: 1, 3: 1, 4: 1}
    assert frequency([]) == {}
    print("All tests passed")