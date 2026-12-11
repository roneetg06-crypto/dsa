"""
Problem : Right Rotate an Array by One Element
Pattern : Traversal / Array Manipulation

Approach (apne shabdon mein):
  1.
  2.
  3.

Time  : O(?)
Space : O(?)
"""


def right_rotate(nums):
    n = len(nums)
    if n == 0 or n == 1: return nums
    right = nums[-1]
    nums[:] = [right] + nums[0 : n-1]
    return nums


if __name__ == "__main__":
    assert right_rotate([1, 2, 3, 4, 5]) == [5, 1, 2, 3, 4]
    assert right_rotate([1]) == [1]
    assert right_rotate([]) == []
    assert right_rotate([10, 20]) == [20, 10]
    assert right_rotate([1, 1, 2, 2]) == [2, 1, 1, 2]
    assert right_rotate([-3, -1, -7]) == [-7, -3, -1]
    assert right_rotate([0, 0, 0]) == [0, 0, 0]

    print("All tests passed")