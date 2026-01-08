"""
LeetCode Problem 387: First Unique Character in a String
Difficulty: Easy
Link: https://leetcode.com/problems/first-unique-character-in-a-string/

Problem Description:
Given a string s, find the first non-repeating character in it and return its index. 
If it does not exist, return -1.

Example:
Input: s = "leetcode"
Output: 0

Input: s = "loveleetcode"
Output: 2

Input: s = "aabb"
Output: -1

Approach:
Count character frequencies, then iterate through string to find first character with count 1.

Time Complexity: O(n)
Space Complexity: O(1) - limited to 26 characters
"""


def first_unique_character(s: str) -> int:
    """
    >>> first_unique_character("leetcode")
    0
    >>> first_unique_character("loveleetcode")
    2
    >>> first_unique_character("aabb")
    -1
    """
    from collections import Counter
    counts = Counter(s)
    
    for i, char in enumerate(s):
        if counts[char] == 1:
            return i
    
    return -1


if __name__ == '__main__':
    import doctest
    doctest.testmod()
    print("All tests passed!")
