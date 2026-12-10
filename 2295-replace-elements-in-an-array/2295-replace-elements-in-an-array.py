class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        ind={j:i for i,j in enumerate(nums)}
        for h,n in operations:
            i=ind[h]
            nums[i]=n
            del ind[h]
            ind[n]=i
        return nums

        