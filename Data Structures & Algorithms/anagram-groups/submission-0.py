class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for word in strs:
            sortedS = ''.join(sorted(word))
            d[sortedS] = d.get(sortedS, []) + [word]
        return list(d.values())