def best_square(grid, k):
    m = len(grid)
    n = len(grid[0])
    pre = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            pre[i][j] = (grid[i - 1][j - 1] + pre[i - 1][j] + pre[i][j - 1] - pre[i - 1][j - 1])
    best = None
    for row in range(m - k + 1):
        for col in range(n - k + 1):
            result = (pre[row + k][col + k] - pre[row][col + k] - pre[row + k][col] + pre[row][col])
            if best is None or result > best[0]:
                best = (result, row, col)
    return best

assert best_square([[1, 2], [3, 4]], 2) == (10, 0, 0)
assert best_square([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2) == (28, 1, 1)
assert best_square([[-5, -1], [-3, -4]], 1) == (-1, 0, 1)