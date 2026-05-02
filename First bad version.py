# Simulated isBadVersion API
def isBadVersion(version):
    return version >= first_bad 

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid   
            else:
                left = mid + 1  
        return left
n = int(input("Enter total number of versions: "))
first_bad = int(input("Enter the first bad version: "))
sol = Solution()
print("The first bad version is:", sol.firstBadVersion(n))
