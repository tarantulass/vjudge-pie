# tabulated version memoized version failed
row, col = map(int, input().split())
matrix = [list(map(int, input().split())) for i in range(row)]

dp = [row[:] for row in matrix]

for i in range(1, row):
    dp[i][0] = dp[i-1][0] + matrix[i][0]  # can only come from above

for j in range(1, col):
    dp[0][j] = dp[0][j-1] + matrix[0][j]  # can only come from left

for i in range(1, row):
    for j in range(1, col):
        dp[i][j] = matrix[i][j] + min(dp[i-1][j], dp[i][j-1])

print(dp[row-1][col-1])
