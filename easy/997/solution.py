# O(n + E) or strictly talking it is O(n^2) because is upper bounded to E=n(n-1)
class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        incoming = defaultdict(int)
        outgoing = defaultdict(int)

        for a, b in trust:
            incoming[b] += 1
            outgoing[a] += 1

        for i in range(1, n + 1):
            if incoming[i] == n - 1 and outgoing[i] == 0:
                return i

        return -1