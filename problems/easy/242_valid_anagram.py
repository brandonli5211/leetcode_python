"""
LeetCode Problem 242: Valid Anagram
Difficulty: Easy
Link: https://leetcode.com/problems/valid-anagram/

Problem Description:
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, 
typically using all the original letters exactly once.

Example:
Input: s = "anagram", t = "nagaram"
Output: true

Input: s = "rat", t = "car"
Output: false

Approach:
Count character frequencies in both strings and compare.

Time Complexity: O(n)
Space Complexity: O(1) - limited to 26 characters
"""


def valid_anagram(s: str, t: str) -> bool:
    """
    >>> valid_anagram("anagram", "nagaram")
    True
    >>> valid_anagram("leetcode", "code")
    False
    >>> valid_anagram("rat", "car")
    False
    """
    if len(s) != len(t):
        return False
    
    from collections import Counter
    return Counter(s) == Counter(t)


if __name__ == '__main__':
    import doctest
    doctest.testmod()
    print("All tests passed!")
