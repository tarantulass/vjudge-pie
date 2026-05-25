# import 
import sys
sys.setrecursionlimit(100000)
from functools import lru_cache
import math
# inputs
# use of unpacking *
row, col = map(int, input().split())

# store and processing
matrix = [list(map(int, input().split())) for i in range(row)]
#below is older method
#for i in range(row):
#	for j in range(col):

# now running dp
# again index as it is going to be recurison
# we take max of path1 , path2, path3 or simply do sumval = max(sumval, maxsum)
@lru_cache(maxsize=None)
def maxsum(rowindex, colindex):
	sumval = 0
	curr = matrix[rowindex][colindex]
	if rowindex==row-1:
		return curr
	if colindex==0:
		path1, path2= (rowindex+1, colindex), (rowindex+1, colindex+1)
		sumval+= curr + max(maxsum(*path1), maxsum(*path2))
	elif colindex==col-1:
		path1, path2 = (rowindex+1, colindex-1), (rowindex+1, colindex)
		sumval+= curr + max(maxsum(*path1), maxsum(*path2))

	else:
		path1, path2, path3 = (rowindex+1, colindex-1), (rowindex+1, colindex), (rowindex+1,colindex+1)
		sumval+= curr + max(maxsum(*path1), maxsum(*path2), maxsum(*path3))

	return sumval
# matrix cant be  cached in lru_cache as everything gets cached in the arguments
# 0 based indexing
result = -1*math.inf
#for i in range(row):
for j in range(col):
	result = max(result, maxsum(0, j))
print(result)
