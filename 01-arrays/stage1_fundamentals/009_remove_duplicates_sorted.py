"""
Problem : Remove Duplicates from a Sorted Array
Pattern : Two Pointers

Approach 1 (Brute Force Approach):
  1. Create a dictionary and store the element 
  2. Insert the element in the list and return the lenght of dictionary

Time  : O(N)
Space : O(N)
"""


def remove_duplicates(nums):
    n = len(nums)
    hash_map = {}
    for i in range(n):
        hash_map[nums[i]] = 0

    # Inserting the element into original list 
    for key in hash_map:
        nums[i] = key
    
    m = len(hash_map)
    return m 

if __name__ == "__main__":
    assert remove_duplicates([1, 1, 2]) == 2
    assert remove_duplicates([0, 0, 1, 1, 2, 3, 3]) == 4
    assert remove_duplicates([1, 2, 3, 4]) == 4
    assert remove_duplicates([1, 1, 1, 1]) == 1
    assert remove_duplicates([1]) == 1
    print("All tests passed")



"""
Problem : Remove Duplicates from a Sorted Array
Pattern : Two Pointers

Approach 2 (Optimal Approach):
  1. Using Two Pointer Approach 

Time  : O(N)
Space : O(1)
"""


def remove_duplicates(nums):
    n = len(nums)
    i = 0
    j = 1
    while j < n:
        if nums[i] != nums[j]:
            i += 1
            nums[i], nums[j] = nums[j], nums[i]

        j += 1

    return i + 1

if __name__ == "__main__":
    assert remove_duplicates([1, 1, 2]) == 2
    assert remove_duplicates([0, 0, 1, 1, 2, 3, 3]) == 4
    assert remove_duplicates([1, 2, 3, 4]) == 4
    assert remove_duplicates([1, 1, 1, 1]) == 1
    assert remove_duplicates([1]) == 1
    print("All tests passed")