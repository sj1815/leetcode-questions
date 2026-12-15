class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        result = []

        def dfs(r, c):
            nonlocal max_r, max_c

            if r < 0 or c < 0 or r >= m or c >= n or land[r][c] == 0:
                return

            land[r][c] = 0

            max_r = max(max_r, r)
            max_c = max(max_c, c)

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    max_r, max_c = i, j

                    dfs(i, j)

                    result.append([i, j, max_r, max_c])

        return result