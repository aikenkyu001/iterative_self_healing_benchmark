import json

def coin_change(coins: list[int], amount: int) -> str:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], 1 + dp[i - coin])
    
    if dp[amount] == float('inf'):
        return json.dumps(-1)
    else:
        return json.dumps(int(dp[amount]))