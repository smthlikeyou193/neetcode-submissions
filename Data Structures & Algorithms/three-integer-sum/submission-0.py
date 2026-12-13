class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        l = []
        s = set()
        answer_set = []
        for i in range(len(nums)):
            target = -nums[i]
            for j in range(len(nums)):
                if i==j:
                    continue
                comp = target - nums[j]
                if comp in s:
                    if set([nums[i], nums[j], comp]) not in answer_set:
                        l.append([nums[i], nums[j], comp])
                        answer_set.append(set([nums[i], nums[j], comp]))
                else:
                    s.add(nums[j])
            s.clear()
        return l