class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        substring, substring_set = [], set()
        left = 0

        for right, char in enumerate(s):

            if char in substring_set:
                idx = substring.index(char)
                left = idx + 1
                for _char in substring[:left]:
                    substring_set.remove(_char)
                substring = substring[left:]
                # substring_set.remove(char)

            substring.append(char)
            substring_set.add(char)
            max_len = max(max_len, len(substring))

        return max_len