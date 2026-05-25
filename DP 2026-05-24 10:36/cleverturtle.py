import math
m, n = map(int, input().split())

# just use of combinatorics like H and V transits
# we have a totoal of m+n-2 H and V and we choose any one of m-1 to get answer

print(math.factorial(m+n-2)//((math.factorial(n-1))*(math.factorial(m-1))))
