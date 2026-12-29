class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hash_table = {}
        out = []

        for i, num in enumerate(nums):
            diff = target - num

            if diff in hash_table:
                return [i, hash_table[diff]]

            hash_table[num] = i