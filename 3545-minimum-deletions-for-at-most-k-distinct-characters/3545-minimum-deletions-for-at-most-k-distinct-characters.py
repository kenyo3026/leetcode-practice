class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hash_table = {char:0 for char in s}
        for char in s:
            hash_table[char] += 1

        nset = len(hash_table)
        return sum(nsmallest(nset-k, hash_table.values()))
