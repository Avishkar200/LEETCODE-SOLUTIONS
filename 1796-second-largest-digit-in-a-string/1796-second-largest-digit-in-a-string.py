class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if i in "1234567890":
                a.append(int(i))
        r=sorted(set(a))
        if len(r)>1:
            return r[-2]
        return -1