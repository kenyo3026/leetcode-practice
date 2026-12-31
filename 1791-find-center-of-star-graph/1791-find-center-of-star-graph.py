class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        cand1, cand2 = edges[0]

        if len(edges) < 3:
            return cand1 if cand1 in edges[1] else cand2

        elif cand1 in edges[1] or cand1 in edges[2]:
            return cand1

        return cand2