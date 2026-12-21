class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""

        start, end = 0, 0

        def expand(left: int, right: int) -> tuple[int, int]:
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - 1

        for i in range(len(s)):
            for l, r in ((i, i), (i, i + 1)):
                cand_l, cand_r = expand(l, r)
                if cand_r - cand_l > end - start:
                    start, end = cand_l, cand_r

        return s[start : end + 1]
