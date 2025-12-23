def find_coins_greedy(amount, coins=(50, 25, 10, 5, 2, 1)):
    coins = sorted(coins, reverse=True)
    result = {}

    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count

    return result


print(find_coins_greedy(113))