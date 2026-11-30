"""Experiment 6: 0/1 Knapsack using top-down and bottom-up DP."""
from functools import lru_cache


def knapsack_top_down(weights, values, capacity):
    @lru_cache(maxsize=None)
    def solve(index, remaining):
        if index == len(weights) or remaining == 0:
            return 0
        if weights[index] > remaining:
            return solve(index + 1, remaining)
        include = values[index] + solve(index + 1, remaining - weights[index])
        exclude = solve(index + 1, remaining)
        return max(include, exclude)

    return solve(0, capacity)


def knapsack_bottom_up(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for current_capacity in range(capacity + 1):
            dp[i][current_capacity] = dp[i - 1][current_capacity]
            if weights[i - 1] <= current_capacity:
                dp[i][current_capacity] = max(
                    dp[i][current_capacity],
                    values[i - 1] + dp[i - 1][current_capacity - weights[i - 1]]
                )
    return dp[n][capacity]


if __name__ == "__main__":
    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    capacity = 5
    print("Weights:", weights)
    print("Values:", values)
    print("Capacity:", capacity)
    print("Top-down maximum value:", knapsack_top_down(weights, values, capacity))
    print("Bottom-up maximum value:", knapsack_bottom_up(weights, values, capacity))
