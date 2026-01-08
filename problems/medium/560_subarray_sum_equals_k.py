"""
LeetCode Problem 560: Subarray Sum Equals K
Difficulty: Medium
Link: https://leetcode.com/problems/subarray-sum-equals-k/

Problem Description:
Given an array of integers nums and an integer k, return the total number of subarrays 
whose sum equals to k.

A subarray is a contiguous non-empty sequence of elements within an array.

Example:
Input: nums = [1,1,1], k = 2
Output: 2

Input: nums = [1,2,3], k = 3
Output: 2

Approach:
Use prefix sum with hash map. For each position, check if (current_sum - k) exists in map.

Time Complexity: O(n)
Space Complexity: O(n)
"""


def subarray_sum_equals_k(nums: list[int], k: int) -> int:
    """
    >>> subarray_sum_equals_k([1,1,1], 2)
    2
    >>> subarray_sum_equals_k([1,2,3], 3)
    2
    >>> subarray_sum_equals_k([-1,-1,1], 0)
    1
    """
    from collections import defaultdict
    
    count = 0
    prefix_sum = 0
    sum_count = defaultdict(int)
    sum_count[0] = 1  # Handle case where subarray starts from index 0
    
    for num in nums:
        prefix_sum += num
        if prefix_sum - k in sum_count:
            count += sum_count[prefix_sum - k]
        sum_count[prefix_sum] += 1
    
    return count


if __name__ == '__main__':
    import doctest
    doctest.testmod()
    print("All tests passed!")
