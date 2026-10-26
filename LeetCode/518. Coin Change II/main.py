def change(amount, coins):
    N = len(coins)
    mem = {}
    def phi(n, x):
        key = (n, x)
        if key in mem:
            ans = mem[key]
        else:
            if x == 0:
                ans = 1
            elif n == 0:
                ans = 0
            elif coins[n - 1] > x:
                ans = phi(n - 1, x)
            else:
                ans = phi(n, x - coins[n - 1]) + phi(n - 1, x)

            mem[key] = ans

        return ans
    
    return phi(N, amount)

amount = 5
coins = [1,2,5]
print(change(amount, coins))
amount = 3
coins = [2]
print(change(amount, coins))
amount = 10
coins = [10]
print(change(amount, coins))