class Solution(object):
    def romanToInt(self, s):
        letters = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }

        result = 0

        for i in range(len(s)):
            if i < len(s) - 1 and letters[s[i]] < letters[s[i + 1]]:
                result -= letters[s[i]]
            else:
                result += letters[s[i]]

        return result