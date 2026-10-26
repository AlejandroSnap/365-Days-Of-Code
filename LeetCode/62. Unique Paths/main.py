def uniquePaths(m, n):
    """
    :type m: int
    :type n: int
    :rtype: int
    """
    M = m
    N = n
    mem = {}
    def phi(m, n):
        key = (m, n)
        if key in mem:
            ans = mem[key]
        else:
            if m == M and n == N:
                ans = 1
            elif m > M or n > N:
                ans = 0
            else:
                ans = phi(m, n + 1) + phi(m + 1, n)
            mem[key] = ans
        return ans

    return phi(1, 1)

for m, n in ((3, 7), (3, 2)):
    print(uniquePaths(m, n))