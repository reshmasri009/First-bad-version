# First-bad-version
solved first bad version using binary search
#ALGORITHM
check the mid  version
the first bad version must be at mid or before-move left
if mid version is good it is after mid -move right
continue until left meets right
return left
#COMPLEXITY
TIME-O(lonn)
SPACE-O(1)
