class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        
        # A subsequence cannot be longer than the target string
        if n > m:
            return False
        if n <= 1:
            return True

        # pref[i] = earliest index in t where s[0..i] finishes matching
        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1

        # Base case: 0 changes needed (s is already a subsequence of t)
        if pref[n - 1] < m:
            return True

        # suff[i] = latest index in t where s[i..n-1] starts matching
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        # Try replacing s[k] for each index k
        for k in range(n):
            left_bound = -1 if k == 0 else pref[k - 1]
            right_bound = m if k == n - 1 else suff[k + 1]
            
            # Need at least 1 unused character in t strictly between left_bound and right_bound
            if left_bound + 1 < right_bound:
                return True

        return False
