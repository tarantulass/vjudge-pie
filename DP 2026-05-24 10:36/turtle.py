# import
from functools import lru_cache
row, col = map(int, input().split())

# storing and processing
matrix = [list(map(int , input().split())) for i in range(row)]

@lru_cache(maxsize=None)
def turtlego(rowindex, colindex):
	result = 0
	curr = matrix[rowindex][colindex]
	# basecase
	if rowindex==row-1 and colindex==col-1:
		return curr # not result important as we return result at last

	if rowindex==row-1:
		path1 = (rowindex, colindex+1)
		result+=curr + turtlego(*path1)
	elif colindex==col-1:
		path1 = (rowindex+1, colindex)
		result+=curr + turtlego(*path1)
	else:
		path1, path2 = (rowindex+1, colindex), (rowindex, colindex+1)
		result+= curr+ min(turtlego(*path1),turtlego(*path2))
	return result

# always start from the last
ans = turtlego(0,0)
print(ans)

