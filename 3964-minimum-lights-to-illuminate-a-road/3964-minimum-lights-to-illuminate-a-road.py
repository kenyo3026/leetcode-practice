class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        roads = [0] * (n + 1)

        for i in range(n):
            if lights[i] != 0:
                v = lights[i]
                roads[max(0, i-v)] += 1
                roads[min(n, i+v+1)] -= 1

        for i in range(1, n):
            roads[i] += roads[i-1]

        no_bulbs= [0]
        out = 0
        for i in range(n):
            if roads[i] == 0:
                no_bulbs[-1] += 1
            elif roads[i] > 0 and roads[i-1] == 0:
                out += (no_bulbs[-1] + 2) // 3
                no_bulbs.append(0)

        out += (no_bulbs[-1] + 2) // 3
        return out