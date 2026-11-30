class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        pair = [(p,s) for p, s in zip(position, speed)]
        result = []
        for p,s in sorted(pair, reverse=True):
            t = (target - p)/s
            if not result:
                result.append(t)
            elif t > result[-1]:
                result.append(t)

        return len(result)
