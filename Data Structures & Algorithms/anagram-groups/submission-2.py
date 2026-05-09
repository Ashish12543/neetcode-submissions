from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        count = defaultdict(list)

        for str in strs:
            key = "".join(sorted(str))
            count[key].append(str)

        return list(count.values())

        




        