class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        disarr, disarr_set = [], set()
        blacklist = set()

        for word in arr:
            if word in blacklist:
                continue

            if word in disarr_set:
                disarr.remove(word)
                disarr_set.remove(word)
                blacklist.add(word)
                continue

            disarr.append(word)
            disarr_set.add(word)

        return disarr[k-1] if len(disarr) > k-1 else ""