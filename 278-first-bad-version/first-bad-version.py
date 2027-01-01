# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low, high = 0, n - 1
        result = -1
        while low <= high:
            mid = low + ((high - low) // 2)
            is_version_bad = isBadVersion(mid + 1)
            if is_version_bad is True:
                if isBadVersion(mid) is True:
                    high = mid - 1
                else:
                    result = mid + 1
                    break
            else:
                low = mid + 1
        return result
        