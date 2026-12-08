class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()
        def bfs(r: int, c: int) -> int:
            count = 0
            q = deque()
            q.append((r,c))
            visited.add((r,c))
            while q:
                row, col = q.popleft()
                navigations = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                count += 1
                for dr, dc in navigations:
                    r, c = row + dr, col + dc
                    if r in range(rows) and c in range(cols) and (r,c) not in visited and grid[r][c] == 1:
                        q.append((r,c))
                        visited.add((r,c))
            return count
        maxArea = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    maxArea = max(maxArea, bfs(r,c))
        return maxArea


        