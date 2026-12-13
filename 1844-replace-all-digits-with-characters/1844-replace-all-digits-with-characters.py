class Solution:
    def replaceDigits(self, s: str) -> str:
        l = ""
        for i in range(1, len(s), 2):
            l += s[i - 1]
            k = chr(ord(s[i - 1]) + int(s[i]))
            l += k

        # If s has an odd length, append the final leftover character
        if len(s) % 2 == 1:
            l += s[-1]

        return l
