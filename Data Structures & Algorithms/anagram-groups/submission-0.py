class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        map = dict()

        for i,s in enumerate(strs):
            ss = "".join(sorted(s))
            ss_idx_lst = map.get(ss, [])
            ss_idx_lst.append(i)
            map[ss] = ss_idx_lst
        
        for value in map.values():
            sublist = []
            for idx in value:
                sublist.append(strs[idx])
            ans.append(sublist)
        
        return ans
        