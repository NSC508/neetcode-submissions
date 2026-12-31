class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        counter = 0
        ROWS, COLS = len(grid), len(grid[0])

        def bfs(seen, grid, index):
            q = deque()
            q.append(index)
            seen.add(index)
            while q:
                land = q.pop()
                x, y = land[0], land[1]

                new_coords = []
                if x != 0:
                    new_coords.append((x - 1, y))
                if x != ROWS - 1:
                    new_coords.append((x + 1, y))
                if y != 0:
                    new_coords.append((x, y - 1))
                if y != COLS - 1:
                    new_coords.append((x, y + 1))
                
                for new_coord in new_coords:
                    if new_coord not in seen:
                        if grid[new_coord[0]][new_coord[1]] == '1':
                            seen.add(new_coord)
                            q.append(new_coord)
            
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == '1' and (i, j) not in seen:
                    bfs(seen, grid, (i, j))
                    counter += 1

        return counter 

