class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        cand1, cand2 = edges[0]

        if cand1 in edges[1] and cand2 not in edges[1]:
            return cand1

        elif cand2 in edges[1] and cand1 not in edges[1]:
            return cand2

        elif cand1 in edges[1] and cand2 in edges[1]:
            return cand1 if cand1 in edges[2] else cand2