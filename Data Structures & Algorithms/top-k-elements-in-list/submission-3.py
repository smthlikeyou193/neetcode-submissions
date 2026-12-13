class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        l = []
        for i in nums:
            d[i] += 1
        for value, freq in d.items():
            l.append((freq, value))
        l = sorted(l, key = lambda i:i[0], reverse = True)
        return [nums for freq, nums in l[:k]]