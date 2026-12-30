def LCSCheck(S1, S2, m, n):

    dp = [[0] * (n + 1) for i in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):

            if S1[i - 1] == S2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]

            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )

    print("DP Matrix:")

    for row in dp:
        print(row)

    return dp[m][n]


def length(S1, S2):
    return LCSCheck(S1, S2, len(S1), len(S2))


s1 = "ACADB"
s2 = "CBDA"

print("LCS Length:", length(s1, s2))