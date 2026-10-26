def minimumTotal(triangle):
    """
    :type triangle: List[List[int]]
    :rtype: int
    """
    N = len(triangle)
    mem = {}
    def phi(n, m):
        key = (n, m)
        if key in mem:
            ans = mem[key]
        else:
            if n == N + 1:
                ans = 0
            else:
                ans = triangle[n - 1][m - 1] + min(phi(n + 1, m), phi(n + 1, m + 1))
        
            mem[key] = ans
        return ans

    return phi(1, 1)


t = [[2],[3,4],[6,5,7],[4,1,8,3]]
print(minimumTotal(t))

t = [[-1],[2,3],[1,-1,-3]]
print(minimumTotal(t))