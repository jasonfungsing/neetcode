class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        s = []
        answer = [0] * len(temperatures)
        for i,v in enumerate(temperatures):
            while s and temperatures[s[-1]] < v:
                p = s.pop()
                answer[p] = i - p
            s.append(i)

        return answer