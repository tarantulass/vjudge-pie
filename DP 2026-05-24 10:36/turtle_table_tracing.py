# built over turtle_table
# import
#from functools import lru_cache
row, col = map(int, input().split())

# storing and processing
matrix = [list(map(int , input().split())) for i in range(row)]

#@lru_cache(maxsize=None)
def turtlego(rowindex, colindex):
	result = 0
	curr = matrix[rowindex][colindex]
	# basecase
#	if rowindex==row-1 and colindex==col-1:
#		return curr # not result important as we return result at last

#	if rowindex==row-1:
#		path1 = (rowindex, colindex+1)
#		result+=curr + turtlego(*path1)
#	elif colindex==col-1:
#		path1 = (rowindex+1, colindex)
#		result+=curr + turtlego(*path1)
#	else:
#		path1, path2 = (rowindex+1, colindex), (rowindex, colindex+1)
#		result+= curr+ min(turtlego(*path1),turtlego(*path2))
#	return result
	dp = [[0]*col for _ in range(row)]
	dp[0][0] = matrix[0][0]
	tracer = [[None]*col for _ in range(row)]

	for i in range(1, row):
		dp[i][0] = dp[i-1][0] + matrix[i][0]
		tracer[i][0] = (i-1,0) # it is like parent is previous one

	for j in range(1, col):
		dp[0][j] = dp[0][j-1] + matrix[0][j]
		tracer[0][j] = (0,j-1)

	for i in range(1, row):
		for j in range(1, col):
			if dp[i-1][j]< dp[i][j-1]: # cumsum
				dp[i][j] = matrix[i][j] + dp[i-1][j]
				tracer[i][j] = (i-1,j)
			else:
				dp[i][j] = matrix[i][j] + dp[i][j-1]
				tracer[i][j] = (i, j-1)

	return dp[row-1][col-1], tracer
# always start from the last
ans, tracer = turtlego(0,0)
path = []
r,c = row-1, col-1
#path.append(row, col) # the start 1 based indexing
while (r,c)!=(0,0):
	path.append([r+1,c+1]) # 1 based indexing
	r,c = tracer[r][c]

path.append((1,1))
path.reverse()
print(ans)
for i in range(len(path)):
	print(path[i][0], path[i][1], sep=" ")
#	print("\n")
