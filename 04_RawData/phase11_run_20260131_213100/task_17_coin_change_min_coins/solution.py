import heapq
import json

def coin_change(coins, amount):
    """
    Calculates the minimum number of coins needed to make up a given amount.

    Args:
        coins: A list of coin denominations.
        amount: The target amount.

    Returns:
        A JSON string representing the minimum number of coins needed,
        or -1 if the amount cannot be made up by any combination of the coins.
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)

    if dp[amount] == float('inf'):
        return json.dumps(-1)
    else:
        return json.dumps(dp[amount])