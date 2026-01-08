import doctest


def two_sum(nums: list[int], target: int) -> list[int]:
    """
    >>> two_sum([2, 7, 11, 15], 9)
    [0, 1]
    >>> two_sum([3, 2, 4], 6)
    [1, 2]
    """
    seen = dict()
    seen[nums[0]] = 0
    for i in range(1, len(nums)):
        seen[nums[i]] = i
        if (target - nums[i]) in seen.keys():
            return sorted([i, seen[target - nums[i]]])
    return [-1, -1]


def contains_dupicate(nums: list[int]) -> bool:
    """
    Task: True if any value appears at least twice.
    >>> contains_dupicate([1,2,3,1])
    True
    >>> contains_dupicate([1,2,3,4])
    False
    >>> contains_dupicate([])
    False
    """
    if len(nums) == 0: return False
    return len(set(nums)) != len(nums)


def majority_element(nums: list[int]) -> int:
    """
    Task: Element appearing > n/2 times.

    >>> majority_element([3,2,3])
    3
    >>> majority_element([2,2,1,1,1,2,2])
    2
    >>> majority_element([])
    -1
    """
    elements = {}
    for num in nums:
        if num in elements.keys():
            elements[num] += 1
        else:
            elements[num] = 1

    for key, value in elements.items():
        if value > len(nums) / 2: return key
    return -1


# def k_most_frequent(nums: list[int], k: int) -> list[int]:
#     """
#     Task: Return k most frequent (order doesn’t matter).
#     >>>k_most_frequent([1,1,1,2,2,3], 2)
#     [1,2]
#     >>>k_most_frequent(nums =[1], k=1)
#     [1]
#     >>>k_most_frequent(nums=[4,4,4,5,5,6], k=1)
#     [4]
#     """
#     occurences = {}
#     for num in nums:
#         if num in occurences.keys():
#             occurences[num] += 1
#         else:
#             occurences[num] = 1

def group_anagrams(words: list[str]) -> list[list[str]]:
    """
    Task: Group strings that are anagrams.
    group_anagrams(["eat","tea","tan","ate","nat","bat"] → groups like [["eat","tea","ate"],["tan","nat"],["bat"]]

    [""] → [[""]]

    ["a"] → [["a"]]
    """
    words_so_far = {}
    for word in words:
        current_word = str(sorted(word))
        if current_word not in words_so_far.keys():
            words_so_far[current_word] = [word]
        else:
            words_so_far[current_word].append(word)

    return [values for values in words_so_far.values()]


def first_unique_character(word: str) -> int:
    """
    Task: Return index of first non-repeating char, else -1.

    >>> first_unique_character("leetcode")
    0
    >>> first_unique_character("loveleetcode")
    2
    >>> first_unique_character("aabb")
    -1
    """
    occurences = {}
    for char in word:
        if char not in occurences.keys():
            occurences[char] = 1
        else:
            occurences[char] += 1

    for i in range(len(word)):
        if occurences[word[i]] == 1:
            return i

    return -1


def valid_anagram(s: str, t: str) -> bool:
    """
    Task: True if t is an anagram of s.
    >>> valid_anagram(s="anagram", t="nagaram")
    True
    >>> valid_anagram(s="leetcode", t="code")
    False
    >>> valid_anagram(s="rat", t="car")
    False

    """
    if len(s) != len(t): return False
    occurences_s = {}
    occurences_t = {}
    for char in s:
        if char not in occurences_s.keys():
            occurences_s[char] = 1
        else:
            occurences_s[char] += 1

    for char in t:
        if char not in occurences_t.keys():
            occurences_t[char] = 1
        else:
            occurences_t[char] += 1

    for key in occurences_s.keys():
        if key not in occurences_t or occurences_s[key] != occurences_t[key]:
            return False

    return True


def subarray_sum_equals_k(nums: list[int], k: int) -> int:
    """
    Task: Count subarrays whose sum equals k.

    >>> subarray_sum_equals_k(nums =[1,1,1], k=2)
    2
    >>> subarray_sum_equals_k(nums=[1,2,3], k=3) #(subarrays: [1,2], [3])
    2
    >>> subarray_sum_equals_k(nums=[-1,-1,1], k=0)
    1
    >>> subarray_sum_equals_k(nums = [2,4,-2,5,1], k = 7)
    1
    """
    occurences = {}
    current_sum = 0
    count = 0
    for num in nums:
        current_sum += num
        if (current_sum - k) in occurences.keys():
            count += occurences[current_sum - k]
        if num not in occurences.keys():
            occurences[num] = 1
        else:
            occurences[num] += 1

    return count


if __name__ == '__main__':
    doctest.testmod()
