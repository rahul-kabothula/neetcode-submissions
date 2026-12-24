class Solution {
    public boolean isAnagram(String s, String t) {
        int s_size = s.length(), t_size = t.length();
        if(s_size!=t_size) return false;
        
        Integer[] s_map = new Integer[26];
        Integer[] t_map = new Integer[26];

        Arrays.fill(s_map, 0);
        Arrays.fill(t_map, 0);

        for(int i=0; i<s_size; i++){
            s_map[s.charAt(i)-'a'] = s_map[s.charAt(i)-'a']+1;
            t_map[t.charAt(i)-'a'] = t_map[t.charAt(i)-'a']+1;
        }

        for(int i=0; i<26; i++) if(s_map[i].intValue()!=t_map[i].intValue()) return false;

        return true;
    }
}
