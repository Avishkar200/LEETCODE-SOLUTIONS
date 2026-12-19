class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        k=""
        for i in words:
            k+=i
            if k==s:
                return True
            else:
                continue
        return False