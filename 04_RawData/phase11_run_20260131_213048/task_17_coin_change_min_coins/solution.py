import json

def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], 1 + dp[i - coin])

    result = dp[amount]
    if result == float('inf'):
        return json.dumps(-1)
    else:
        return json.dumps(result)