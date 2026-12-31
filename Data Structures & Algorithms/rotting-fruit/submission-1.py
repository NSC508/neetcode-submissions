class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        seen = set()
        max_minutes = 0
        q = deque()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i, j, 0))
                    seen.add((i, j))

        while q:
            coord = q.popleft()
            x, y, time = coord[0], coord[1], coord[2]
            max_minutes = max(max_minutes, time)
            new_coords = []
            if x != 0:
                new_coords.append((x - 1, y))
            if x != rows - 1:
                new_coords.append((x + 1, y))
            if y != 0:
                new_coords.append((x, y - 1))
            if y != cols - 1:
                new_coords.append((x, y + 1))
            
            for new_coords in new_coords:
                if new_coords not in seen:
                    if grid[new_coords[0]][new_coords[1]] == 1:
                        new_tuple = new_coords + (time + 1,)
                        q.append(new_tuple)
                        seen.add(new_coords)
                        grid[new_coords[0]][new_coords[1]] = 2
            
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    return -1
        
        return max_minutes
                        
