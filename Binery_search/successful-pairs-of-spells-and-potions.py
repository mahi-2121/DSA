from typing import List
from bisect import bisect_left

class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        potions.sort()
        n = len(potions)
        result = []

        for spell in spells:
            target = (success + spell - 1) // spell
            index = bisect_left(potions, target)

            result.append(n - index)

        return result
