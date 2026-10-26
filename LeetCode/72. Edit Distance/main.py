def minDistance(word1, word2):
    """
    :type word1: str
    :type word2: str
    :rtype: int
    """
    N = len(word1)
    M = len(word2)
    mem = {}
    def phi(n, m):
        key = (n, m)
        if key in mem:
            ans = mem[key]
        else:
            if n == 0 or m == 0:
                ans = 0
            elif n == 0:
                ans = phi(n, m - 1)
            elif m == 0:
                ans = phi(n - 1, m)
            else:
                ans = 1 + min(phi(n - 1, m), phi(n, m - 1), phi(n - 1, m - 1))
            mem[key] = ans

        return ans

    return phi(N, M)

word1 = "horse"
word2 = "ros"

print(minDistance(word1, word2))

word1 = "intention"
word2 = "execution"

print(minDistance(word1, word2))