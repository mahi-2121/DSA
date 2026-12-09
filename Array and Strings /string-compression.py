class Solution:
    def compress(self, chars: list[str]) -> int:
        i = 0
        write = 0

        while i < len(chars):
            current = chars[i]
            count = 1

            while i + count < len(chars) and chars[i + count] == current:
                count += 1

            chars[write] = current
            write += 1

            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1

            i += count

        return write
