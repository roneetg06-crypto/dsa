"""
Problem : Left Rotate Array by One
Pattern : Traversal

Approach (apne shabdon mein):
  1. Store the first element in a temporary variable.
  2. Slice the list from from index one to last.
  3. Add the first element in the last element.

Time  : O(N)
Space : O(1)
"""


def left_rotate_by_one(nums):

    if len(nums) == 0 or len(nums) == 1: return nums

    left = nums[0]
    nums[:] = nums[1:] + [left]
    return nums

if __name__ == "__main__":
    nums1 = [1, 2, 3, 4, 5]
    left_rotate_by_one(nums1)
    assert nums1 == [2, 3, 4, 5, 1]

    nums2 = [10, 20, 30]
    left_rotate_by_one(nums2)
    assert nums2 == [20, 30, 10]

    nums3 = [1]
    left_rotate_by_one(nums3)
    assert nums3 == [1]

    nums4 = []
    left_rotate_by_one(nums4)
    assert nums4 == []

    print("All tests passed")