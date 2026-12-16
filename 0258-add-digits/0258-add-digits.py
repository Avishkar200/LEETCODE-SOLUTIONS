class Solution:
    
    def addDigits(self,num):
        l = 0
        while num > 0:
            c = num % 10
            num = num // 10
            l += c
        
        if l > 9:
            return self.addDigits(l)
        
        return l
