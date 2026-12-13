class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hq = [()]
        d = defaultdict(int)
        for i in nums:
            d[i] += 1
        for key,value in d.items():
            heapq.heappush(hq, (value, key))
            if len(hq) > k:
                heapq.heappop(hq)
        return [i[1] for i in hq]