class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        ptr = 0
        j = len(nums)
        while ptr<j-1:
            if nums[ptr] == nums[ptr+1]:
                nums.pop(ptr)
                j-=1
                continue
            ptr+=1
        return len(nums)