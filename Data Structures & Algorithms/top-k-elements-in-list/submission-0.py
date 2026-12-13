class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        l = []
        for i in nums:
            d[i] += 1
        res = sorted(d.items(), key = lambda item: item[1], reverse = True)
        i = 0
        while i<k:
            l.append(res[i][0])
            i+=1
        return l