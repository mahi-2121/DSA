from typing import List
import heapq

class Solution:
    def totalCost(self, costs: List[int], k: int, candidates: int) -> int:
        left = []
        right = []

        i = 0
        j = len(costs) - 1

        while len(left) < candidates and i <= j:
            heapq.heappush(left, costs[i])
            i += 1

        while len(right) < candidates and i <= j:
            heapq.heappush(right, costs[j])
            j -= 1

        total = 0

        for _ in range(k):
            if not right or (left and left[0] <= right[0]):
                total += heapq.heappop(left)

                if i <= j:
                    heapq.heappush(left, costs[i])
                    i += 1

            else:
                total += heapq.heappop(right)

                if i <= j:
                    heapq.heappush(right, costs[j])
                    j -= 1

        return total
