"""
Problem : Count Occurrences in an Array
Pattern : Traversal

Approach (apne shabdon mein):
  1. First iterate the code list   
  2. If found the target add in count plus one 

Time  : O(N)
Space : O(1)
"""


def count_occurrences(nums, target):
    n = len(nums)
    count = 0

    for i in range(0, n):
        if nums[i] == target:
            count += 1

    return count 



if __name__ == "__main__":
    assert count_occurrences([1, 2, 2, 3, 2, 4], 2) == 3
    assert count_occurrences([5, 5, 5], 5) == 3
    assert count_occurrences([1, 2, 3, 4], 7) == 0
    assert count_occurrences([], 1) == 0
    print("All tests passed")