"""
LeetCode Problem 49: Group Anagrams
Difficulty: Medium (but commonly practiced as easy)
Link: https://leetcode.com/problems/group-anagrams/

Problem Description:
Given an array of strings strs, group the anagrams together. You can return the answer in any order.

An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, 
typically using all the original letters exactly once.

Example:
Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

Approach:
Use sorted string as key to group anagrams together.

Time Complexity: O(n * k log k) where n is number of strings, k is average length
Space Complexity: O(n * k)
"""


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """
    >>> result = group_anagrams(["eat","tea","tan","ate","nat","bat"])
    >>> sorted([sorted(group) for group in result])
    [['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']]
    """
    from collections import defaultdict
    
    groups = defaultdict(list)
    for word in strs:
        key = ''.join(sorted(word))
        groups[key].append(word)
    
    return list(groups.values())


if __name__ == '__main__':
    import doctest
    doctest.testmod()
    print("All tests passed!")
