"""
LeetCode Problem 217: Contains Duplicate
Difficulty: Easy
Link: https://leetcode.com/problems/contains-duplicate/

Problem Description:
Given an integer array nums, return true if any value appears at least twice in the array, 
and return false if every element is distinct.

Example:
Input: nums = [1,2,3,1]
Output: true

Input: nums = [1,2,3,4]
Output: false

Approach:
Use a set to track seen numbers. If we encounter a number already in the set, return True.

Time Complexity: O(n)
Space Complexity: O(n)
"""


def contains_duplicate(nums: list[int]) -> bool:
    """
    >>> contains_duplicate([1,2,3,1])
    True
    >>> contains_duplicate([1,2,3,4])
    False
    >>> contains_duplicate([])
    False
    """
    if len(nums) == 0:
        return False
    return len(set(nums)) != len(nums)


if __name__ == '__main__':
    import doctest
    doctest.testmod()
    print("All tests passed!")
