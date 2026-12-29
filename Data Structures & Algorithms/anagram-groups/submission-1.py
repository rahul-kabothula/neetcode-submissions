class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        map = dict()

        for i,s in enumerate(strs):
            ss = "".join(sorted(s))

            if map.get(ss) != None:
                idx = map.get(ss)
                ans[idx].append(s)
            else:
                sublist = [s]
                ans.append(sublist)
            # ss_idx_lst = map.get(ss, [])
            # ss_idx_lst.append(i)
                map[ss] = len(ans)-1
        
        # for value in map.values():
        #     sublist = []
        #     for idx in value:
        #         sublist.append(strs[idx])
        #     ans.append(sublist)
        
        return ans
        