class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        res = []
        groups = defaultdict(list)
        
        for string in strs:
            groups["".join(sorted(string))].append(string)

        return list(groups.values())
        