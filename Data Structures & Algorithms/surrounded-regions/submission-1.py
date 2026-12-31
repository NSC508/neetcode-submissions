class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])
        seen = set()
        q = deque()
        for i in range(rows):
            if board[i][0] == 'O':
                q.append((i, 0))
                seen.add((i, 0))
                board[i][0] = 'Y'
            if board[i][cols - 1] == 'O':
                q.append((i, cols - 1))
                seen.add((i, cols - 1))
                board[i][cols - 1] = 'Y'

        for j in range(cols):
            if board[0][j] == 'O':
                q.append((0, j))
                seen.add((0, j))
                board[0][j] = 'Y'
            if board[rows - 1][j] == 'O':
                q.append((rows - 1, j))
                seen.add((rows - 1, j))
                board[rows - 1][j] = 'Y'
        
        while q:
            coords = q.popleft()
            x, y = coords[0], coords[1]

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
                    if board[new_coord[0]][new_coord[1]] == 'O':
                        board[new_coord[0]][new_coord[1]] = 'Y'
                        seen.add(new_coord)
                        q.append(new_coord)
        
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == 'Y':
                    board[i][j] = 'O'
        
