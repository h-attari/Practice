class Solution:
    def secondHighest(self, s: str) -> int:
        a, b = -1, -1
        for char in s:
            if char.isdigit() is True:
                num = int(char)
                if num > a:
                    b = a
                    a = num
                elif num > b and num != a:
                    b = num
        return b
