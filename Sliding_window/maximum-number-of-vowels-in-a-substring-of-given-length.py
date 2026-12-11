class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        first_window = s[:k]
        count = 0

        for i in first_window:
            if i in "aeiou":
                count += 1

        max_count = count

        for i in range(1, len(s) - k + 1):
            if s[i-1] in "aeiou":
                count -= 1

            if s[i+k-1] in "aeiou":
                count += 1

            max_count = max(max_count, count)

        return max_count
