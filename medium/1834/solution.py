import heapq

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        pending, available = [(et, pt, i) for i, (et, pt) in enumerate(tasks)], []
        heapq.heapify(pending)
        ans, t = [], 0

        while available or pending:
            while pending and pending[0][0] <= t:
                _, pt, i = heapq.heappop(pending)
                heapq.heappush(available, (pt, i))

            if not available:
                t = pending[0][0]
                continue

            pt, i = heapq.heappop(available)
            t += pt
            ans.append(i)

        return ans