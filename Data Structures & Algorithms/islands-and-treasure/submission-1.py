class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        seen = set()
        q = deque()

        treasure_chests = []
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    treasure_chests.append((i, j, 0))
        
        for treasure_chest in treasure_chests:
            x, y = treasure_chest[0], treasure_chest[1]
            q.append(treasure_chest)
            seen.add((x, y))

        while q:
            coord = q.popleft()
            x, y, distance = coord[0], coord[1], coord[2]

            new_coords = []
            if x != 0:
                new_coords.append((x - 1, y))
            if x != rows - 1:
                new_coords.append((x + 1, y))
            if y != 0:
                new_coords.append((x, y - 1))
            if y != cols - 1:
                new_coords.append((x, y + 1))
            
            for new_coord in new_coords:
                if new_coord not in seen:
                    if grid[new_coord[0]][new_coord[1]] == 2147483647:
                        grid[new_coord[0]][new_coord[1]] = distance + 1
                        seen.add(new_coord)
                        new_tuple = new_coord + (distance + 1, )
                        q.append(new_tuple)
            