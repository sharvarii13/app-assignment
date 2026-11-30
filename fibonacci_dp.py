"""Experiment 4: Fibonacci using memoization and tabulation."""
from functools import lru_cache


@lru_cache(maxsize=None)
def fibonacci_memo(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    return fibonacci_memo(n - 1) + fibonacci_memo(n - 2)


def fibonacci_tabulation(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


if __name__ == "__main__":
    number = int(input("Enter n: "))
    print("Using memoization:", fibonacci_memo(number))
    print("Using tabulation:", fibonacci_tabulation(number))
