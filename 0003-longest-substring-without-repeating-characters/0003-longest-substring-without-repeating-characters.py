class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        substring = []
        left = 0

        for right, char in enumerate(s):

            if char in substring:
                idx = substring.index(char)
                left = idx + 1
                substring = substring[left:]

            substring.append(char)
            max_len = max(max_len, len(substring))

        return max_len