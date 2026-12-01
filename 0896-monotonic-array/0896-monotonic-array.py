class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        a=sorted(nums,reverse=True)
        b=sorted(nums)
        if nums==a or nums==b:
            return True
        else:
            return False