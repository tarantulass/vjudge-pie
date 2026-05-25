# got a memory limit exceeded with tracer as well as path should have sticked to only 1
n = int(input())

# process and store
# we have to provide path here !!of the min so problem is 2 folds

matrix = [list(map(int, list(input()))) for i in range(n)]
dp = [[0]*n for i in range(n)]
tracer = [['']*n for i in range(n)]
path = [['.']*n for i in range(n)] # or we can just edit the tracer at the end but lets waste memory

dp[0][0] = matrix[0][0]
#def route(rowindex, colindex):
# for the 1 st row only path i.e from right
for i in range(1, n):
	dp[0][i] = matrix[0][i] + dp[0][i-1]
	tracer[0][i] = "L" # as we want the parent

# for the first column only 1 path i.e from up
for j in range(1, n):
	dp[j][0] = matrix[j][0] + dp[j-1][0]
	tracer[j][0] = "U"

# bottoms up approach
# for the rest all simple for loop
# instead of stroing a tuple lets just store normal strings
for i in range(1,n):
	for j in range(1,n):
		if dp[i-1][j]<dp[i][j-1]:
			dp[i][j] = dp[i-1][j] + matrix[i][j]
			tracer[i][j] = "U"
		else:
			dp[i][j] = dp[i][j-1] + matrix[i][j]
			tracer[i][j] = "L"

# path array creation
#path[n-1,n-1] = "#"
r,c = n-1, n-1
while (r,c)!=(0,0):
	path[r][c] = "#"
	if tracer[r][c]=="U":
		r=r-1
	else:
		c=c-1

path[0][0] = "#"
# printing final answer
for i in range(n):
	print(''.join(path[i]))


