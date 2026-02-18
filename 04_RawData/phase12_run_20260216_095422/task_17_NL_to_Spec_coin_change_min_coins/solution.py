import json
import math

def coin_change(coins: list[int], amount: int) -> str:
    """
    Calculates the minimum number of coins needed to make up a given amount.

    Args:
        coins: A list of integers representing the available coin denominations.
        amount: An integer representing the total amount for which to make change.

    Returns:
        A JSON string representing a single integer, which is the minimum number of coins needed,
        or -1 if the amount cannot be made.
    """

    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], 1 + dp[i - coin])

    if dp[amount] == float('inf'):
        result = -1
    else:
        result = dp[amount]

    return json.dumps(result)