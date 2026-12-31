class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        seen = set()
        max_area = 0

        def bfs(seen, grid, index):
            q = deque()
            counter = 1
            seen.add(index)
            q.append(index)
            
            while q:
                coord = q.popleft()

                x, y = coord[0], coord[1]

                new_coords = []

                if x != 0:
                    new_coords.append((x - 1, y))
                if x != ROWS - 1:
                    new_coords.append((x + 1, y))
                if y != 0:
                    new_coords.append((x, y - 1))
                if y != COLS -1:
                    new_coords.append((x, y + 1))

                for new_coord in new_coords:
                    if new_coord not in seen:
                        if grid[new_coord[0]][new_coord[1]] == 1:
                            q.append(new_coord)
                            seen.add(new_coord)
                            counter += 1
            
            return counter
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    if (i, j) not in seen:
                        size = bfs(seen, grid, (i, j))
                        max_area = max(max_area, size)
        

        return max_area