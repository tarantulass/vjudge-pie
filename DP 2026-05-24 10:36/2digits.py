n = int(input())

def dp(count, lastdigit, index, curr):
	if index==n:
#		print(curr)
		return 1
	result = 0
	for i in [5,9]:
		if i==lastdigit and count==2:
			continue
		else:
			if i==lastdigit:
				count = count+1
			else:
				count = 1
			result+=dp(count, i, index+1, curr+str(i))
	return result

#memo = {}
# we start with already one thing
answer = dp(1, 5, 1, " ")
print(2*answer)
