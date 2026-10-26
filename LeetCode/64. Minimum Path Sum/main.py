def minPathSum(grid):
    """
    :type grid: List[List[int]]
    :rtype: int
    """
    N = len(grid)
    M = len(grid[0])
    mem = {}
    def phi(n, m):
        key = (n, m)

        if key in mem:
            ans = mem[key]
        else:
            num = grid[n - 1][m - 1]
            if n == N and m == M:
                ans = num
            elif n == N:
                ans = num + phi(n, m + 1)
            elif m == M:
                ans = num + phi(n + 1, m)
            else:
                ans = num + min(phi(n, m + 1), phi(n + 1, m))

            mem[key] = ans
        return ans

    return phi(1, 1)

g = [[1,3,1],[1,5,1],[4,2,1]]
print(minPathSum(g))

g = [[1,2,3],[4,5,6]]
print(minPathSum(g))