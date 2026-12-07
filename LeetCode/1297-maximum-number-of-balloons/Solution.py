class Solution:
    def maxNumberOfBalloons(self, text):
        count = {}

        for char in text:
            count[char] = count.get(char, 0) + 1

        balloon = "balloon"

        result = float('inf')

        for char in set(balloon):
            required = balloon.count(char)
            available = count.get(char, 0)

            result = min(result, available // required)

        return result