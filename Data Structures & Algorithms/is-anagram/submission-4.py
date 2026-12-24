class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False

        s_arr = [0]*26
        t_arr = [0]*26

        for i in range(0, len(s)):
            s_arr[ord(s[i])-ord('a')] = s_arr[ord(s[i])-ord('a')]+1
            t_arr[ord(t[i])-ord('a')] = t_arr[ord(t[i])-ord('a')]+1
        
        for i in range(0, 26):
            if(s_arr[i] != t_arr[i]):
                return False
        
        return True