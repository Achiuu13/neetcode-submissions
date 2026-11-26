class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        
        if rootX == rootY: return False
        if self.size[rootX] < self.size[rootY]:
            rootX, rootY = rootY, rootX
        self.parent[rootY] = rootX
        self.size[rootX] += self.size[rootY]
        return True
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROW, COL = len(board), len(board[0])
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        dsu = DSU(ROW * COL + 1)
        boundary = ROW * COL

        for r in range(ROW):
            for c in range(COL):
                if board[r][c] == 'O':
                    index = r * COL + c
                    if r == 0 or c == 0 or r == ROW - 1 or c == COL - 1:
                        dsu.union(index, boundary)
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < ROW and 0 <= nc < COL and board[nr][nc] == 'O':
                            nei_index = nr * COL + nc
                            dsu.union(index, nei_index)
        
        for r in range(ROW):
            for c in range(COL):
                if board[r][c] == "O":
                    index = r * COL + c
                    if dsu.find(index) != dsu.find(boundary):
                        board[r][c] = 'X'
                    
        
                    