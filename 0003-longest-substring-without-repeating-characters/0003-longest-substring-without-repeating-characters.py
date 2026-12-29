class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        walk = deque([])
        l, max_l = 0, 0

        for i, char in enumerate(s):
            if not char in walk:
                walk.append(char)
                l += 1
                max_l = max(max_l, l)
            else:
                while char in walk:
                    walk.popleft()
                    l -= 1
                walk.append(char)
                l += 1

        return max_l