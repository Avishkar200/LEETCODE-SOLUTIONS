from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        l=[]
        a=Counter(bulbs)
        for i,j in a.items():
            if j%2==0:
                continue
            else:
                l.append(i)
        return sorted(l)

