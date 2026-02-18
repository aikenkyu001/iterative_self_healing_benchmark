import json
import math

def coin_change(coins: list[int], amount: int) -> str:
    """
    This function solves the Coin Change problem, finding the minimum number of coins needed to make up a given amount.

    Args:
    coins (list[int]): A list of integers representing the available coin denominations.
    amount (int): An integer representing the total amount for which to make change.

    Returns:
    str: A JSON string representing a single integer, which is the minimum number of coins needed, or -1 if the amount cannot be made.
    """
    
    # Initialize dp array
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0  # 0 coins needed for amount 0

    # Fill dp array
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], 1 + dp[i - coin])

    # Result
    if dp[amount] == float('inf'):
        return json.dumps(-1)
    else:
        return json.dumps(dp[amount])