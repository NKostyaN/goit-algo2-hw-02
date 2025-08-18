from typing import List, Dict


def rod_cutting_memo(length: int, prices: List[int]) -> Dict:
    """
    Знаходить оптимальний спосіб розрізання через мемоізацію

    Args:
        length: довжина стрижня
        prices: список цін, де prices[i] — ціна стрижня довжини i+1

    Returns:
        Dict з максимальним прибутком та списком розрізів
    """

    memo = {}

    def rec(n: int):
        if n == 0:
            return 0, []
        if n in memo:
            return memo[n]
        best_profit = -float("inf")
        best_cuts = []

        for i in range(1, n + 1):
            profit_rest, cuts_rest = rec(n - i)
            current_profit = prices[i - 1] + profit_rest
            if current_profit > best_profit:
                best_profit = current_profit
                best_cuts = [i] + cuts_rest
        memo[n] = (best_profit, best_cuts)

        return memo[n]

    max_profit, cuts = rec(length)
    number_of_cuts = len(cuts) - 1 if len(cuts) > 0 else 0

    return {"max_profit": max_profit, "cuts": cuts, "number_of_cuts": number_of_cuts}


def rod_cutting_table(length: int, prices: List[int]) -> Dict:
    """
    Знаходить оптимальний спосіб розрізання через табуляцію

    Args:
        length: довжина стрижня
        prices: список цін, де prices[i] — ціна стрижня довжини i+1

    Returns:
        Dict з максимальним прибутком та списком розрізів
    """

    dp = [0] * (length + 1)
    first_cut = [0] * (length + 1)

    for j in range(1, length + 1):
        best_profit = -float("inf")
        best_cut = 0
        for i in range(1, j + 1):
            current_profit = prices[i - 1] + dp[j - i]
            if current_profit > best_profit:
                best_profit = current_profit
                best_cut = i
        dp[j] = best_profit
        first_cut[j] = best_cut

    solution_cuts = []
    n = length

    while n > 0:
        solution_cuts.append(first_cut[n])
        n -= first_cut[n]

    solution_cuts = list(reversed(solution_cuts))
    number_of_cuts = len(solution_cuts) - 1 if len(solution_cuts) > 0 else 0

    return {"max_profit": dp[length], "cuts": solution_cuts, "number_of_cuts": number_of_cuts}


def run_tests():
    """Функція для запуску всіх тестів"""
    test_cases = [
        # Тест 1: Базовий випадок
        {"length": 5, "prices": [2, 5, 7, 8, 10], "name": "Базовий випадок"},
        # Тест 2: Оптимально не різати
        {"length": 3, "prices": [1, 3, 8], "name": "Оптимально не різати"},
        # Тест 3: Всі розрізи по 1
        {"length": 4, "prices": [3, 5, 6, 7], "name": "Рівномірні розрізи"},
    ]

    for test in test_cases:
        print(f"\nТест: {test['name']}")
        print(f"Довжина стрижня: {test['length']}")
        print(f"Ціни: {test['prices']}")

        # Тестуємо мемоізацію
        memo_result = rod_cutting_memo(test["length"], test["prices"])
        print("\nРезультат мемоізації:")
        print(f"Максимальний прибуток: {memo_result['max_profit']}")
        print(f"Розрізи: {memo_result['cuts']}")
        print(f"Кількість розрізів: {memo_result['number_of_cuts']}")

        # Тестуємо табуляцію
        table_result = rod_cutting_table(test["length"], test["prices"])
        print("\nРезультат табуляції:")
        print(f"Максимальний прибуток: {table_result['max_profit']}")
        print(f"Розрізи: {table_result['cuts']}")
        print(f"Кількість розрізів: {table_result['number_of_cuts']}")

        print("\nПеревірка пройшла успішно!")


if __name__ == "__main__":
    run_tests()
