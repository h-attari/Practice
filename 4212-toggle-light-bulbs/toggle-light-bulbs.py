class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        cnt = Counter(bulbs)
        return sorted(b for b, c in cnt.items() if c % 2 == 1)