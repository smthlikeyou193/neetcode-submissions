class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lp, rp = 1, 1
        l = []
        for i in range(len(nums)):
            l.append(lp)
            lp *= nums[i]
        for i in range(len(nums)-1, -1, -1):
            l[i] *= rp
            rp *= nums[i]
        return l