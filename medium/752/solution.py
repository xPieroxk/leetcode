class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        def get_neighbors(code):
            neighbors = []
            for i, wheel in enumerate(code):
                wheel = int(wheel)
                neighbors.append(code[:i] + str((wheel + 1) % 10) + code[i + 1:])
                neighbors.append(code[:i] + str((wheel - 1) % 10) + code[i + 1:])
            return neighbors

        visited = set(deadends)
        if '0000' in visited: return -1
        steps = 0
        q = deque(['0000'])
        while q:
            for _ in range(len(q)):
                curr = q.popleft()
                if curr == target:
                    return steps

                for nei in get_neighbors(curr):
                    if not nei in visited:
                        q.append(nei)
                        visited.add(nei)
            steps += 1

        return -1
