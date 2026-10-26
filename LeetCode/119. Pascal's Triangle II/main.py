def getRow(rowIndex):
    """
    :type rowIndex: int
    :rtype: List[int]
    """
    if rowIndex == 0:
        ans = [1]
    elif rowIndex == 1:
        ans = [1, 1]
    else:
        N = rowIndex + 1
        dp = [[1] * N, [1] * N]
        i = 2
        while i < N + 1:
            n = i % 2
            c = 1 - n
            for j in range(1, i):
                dp[n][j] = dp[c][j - 1] + dp[c][j]
            i += 1
        ans = dp[i % 2][0:N]


    return ans


for r in (3, 0, 1):
    print(getRow(r))