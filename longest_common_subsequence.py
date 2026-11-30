"""Experiment 5: Find the Longest Common Subsequence (LCS)."""


def longest_common_subsequence(first, second):
    rows, cols = len(first), len(second)
    dp = [[0] * (cols + 1) for _ in range(rows + 1)]

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Reconstruct one longest common subsequence.
    i, j = rows, cols
    result = []
    while i > 0 and j > 0:
        if first[i - 1] == second[j - 1]:
            result.append(first[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    result.reverse()
    return "".join(result), dp[rows][cols]


if __name__ == "__main__":
    sequence1 = input("Enter first sequence: ")
    sequence2 = input("Enter second sequence: ")
    subsequence, length = longest_common_subsequence(sequence1, sequence2)
    print("Longest Common Subsequence:", subsequence)
    print("Length:", length)
