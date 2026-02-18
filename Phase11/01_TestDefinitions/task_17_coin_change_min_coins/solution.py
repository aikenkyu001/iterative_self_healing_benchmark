import json

def coin_change(coins, amount):
    """
    Finds the fewest number of coins needed to make up a given amount.
    Returns -1 if the amount cannot be made up.
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], 1 + dp[i - coin])
            
    result = dp[amount] if dp[amount] != float('inf') else -1
    return json.dumps(result)
