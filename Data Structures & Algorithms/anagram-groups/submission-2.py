from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        group = defaultdict(list)

        for word in strs:

            keys = "".join(sorted(word))

            group[keys].append(word)

        return list(group.values())



