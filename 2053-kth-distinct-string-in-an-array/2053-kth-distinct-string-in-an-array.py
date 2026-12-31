class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        disarr = []
        blacklist = set()

        for word in arr:
            if word in blacklist:
                continue

            if word in disarr:
                disarr.remove(word)
                blacklist.add(word)
                continue

            disarr.append(word)

        return disarr[k-1] if len(disarr) > k-1 else ""