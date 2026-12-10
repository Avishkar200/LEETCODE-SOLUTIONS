class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        ind={j:i for i,j in enumerate(nums)}
        for h,n in operations:
            l=ind[h]
            nums[l]=n
            del ind[h]
            ind[n]=l
        return nums

        