class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        res = []
        groups = defaultdict(list)
        
        for i, string in enumerate(strs):
            groups["".join(sorted(string))].append(strs[i])

        for group in groups.values():
                res.append(group)
        return res
        