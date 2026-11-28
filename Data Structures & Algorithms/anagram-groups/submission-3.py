class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grp = []
        seen = defaultdict(list)
        dummy = strs.copy()
        for i in range(len(strs)):
            dm = sorted(dummy[i])
            seen[tuple(dm)].append(strs[i])
        for _, value in seen.items():
            grp.append(value)
        
        return grp