def find_min_coins(amount, coins=(50, 25, 10, 5, 2, 1)):
    coins = sorted(coins, reverse=True)
    n = len(coins)
    INF = 10**9

    # K[i][w] = мін кількість монет для суми w, якщо можна використовувати перші i монет
    K = [[INF for w in range(amount + 1)] for i in range(n + 1)]

    # база: сума 0 = 0 монет
    for i in range(n + 1):
        K[i][0] = 0

    # заповнюємо таблицю знизу вгору
    for i in range(1, n + 1):
        coin = coins[i - 1]
        for w in range(1, amount + 1):
            # варіант 1: не беремо coin
            K[i][w] = K[i - 1][w]

            # варіант 2: беремо coin (можна брати багато разів => K[i][w - coin])
            if w >= coin and K[i][w - coin] != INF:
                K[i][w] = min(K[i][w], K[i][w - coin] + 1)

    # відновлення набору монет (щоб повернути словник, як в умові)
    result = {}
    i = n
    w = amount

    while w > 0 and i > 0:
        coin = coins[i - 1]

        # якщо значення прийшло з рядка вище — монету не брали
        if K[i][w] == K[i - 1][w]:
            i -= 1
        else:
            # монету брали
            result[coin] = result.get(coin, 0) + 1
            w -= coin  # залишаємося на тому ж i (бо можна брати ще раз)

    return result
print(find_min_coins(113))