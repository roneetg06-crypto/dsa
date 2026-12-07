"""
Problem : Move Zeros to End
Pattern : Two Pointers / Traversal

Approach (apne shabdon mein):
  1. First iterate through the list.
  2. If the element is non-zero, move it to the
     correct position.
  3. After moving all non-zero elements, fill
     the remaining positions with zeros.

Time  : O(N)
Space : O(1)
"""


def move_zeros(nums):
    n = len(nums)
    index = 0

    for i in range(n):
        if nums[i] != 0:
            nums[index] = nums[i]
            index += 1

    while index < n:
        nums[index] = 0
        index += 1


if __name__ == "__main__":
    nums1 = [0, 1, 0, 3, 12]
    move_zeros(nums1)
    assert nums1 == [1, 3, 12, 0, 0]

    nums2 = [0, 0, 1]
    move_zeros(nums2)
    assert nums2 == [1, 0, 0]

    nums3 = [1, 2, 3]
    move_zeros(nums3)
    assert nums3 == [1, 2, 3]

    nums4 = [0, 0, 0]
    move_zeros(nums4)
    assert nums4 == [0, 0, 0]

    nums5 = []
    move_zeros(nums5)
    assert nums5 == []

    print("All tests passed")