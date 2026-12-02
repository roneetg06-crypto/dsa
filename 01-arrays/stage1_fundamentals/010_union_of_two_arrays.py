"""
Problem : Union of Two Arrays
Pattern : Two Pointers / Hash Set

Approach (apne shabdon mein):
  1.
  2.

Time  : O(?)
Space : O(?)
"""


def union(nums1, nums2):
    n = len(nums1)
    m = len(nums2)
    result = []
    i, j = 0, 0

    while i < n and j < m:
        if nums1[i] < nums2[j]:
            if nums1[i] not in result:
                result.append(nums1[i])
            i += 1

        else:
            if nums2[j] not in result:
                result.append(nums2[j])
            j += 1

    while i < n:
        if nums1[i] not in result:
            result.append(nums1[i])
        i += 1

    while j < m:
        if nums2[j] not in result:
            result.append(nums2[j])
        j += 1

    return result
        


if __name__ == "__main__":
    assert union([1, 2, 3, 4], [3, 4, 5, 6]) == [1, 2, 3, 4, 5, 6]
    assert union([1, 1, 2, 2], [2, 3, 3, 4]) == [1, 2, 3, 4]
    assert union([1, 2, 3], []) == [1, 2, 3]
    assert union([], [4, 5, 6]) == [4, 5, 6]
    assert union([], []) == []
    print("All tests passed")