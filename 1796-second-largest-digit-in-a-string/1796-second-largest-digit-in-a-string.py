class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1

        for char in s:
            if char.isdigit():
                num = int(char)

                if num > first:
                    second = first
                    first = num
                elif first > num > second:
                    second = num

        return second