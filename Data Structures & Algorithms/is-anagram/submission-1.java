class Solution {
    public boolean isAnagram(String s, String t) {
        int s_size = s.length(), t_size = t.length();
        if(s_size!=t_size) return false;
        
        HashMap<Character, Integer> s_map = new HashMap<>();
        HashMap<Character, Integer> t_map = new HashMap<>();

        for(int i=0; i<s_size; i++){
            s_map.put(s.charAt(i), s_map.getOrDefault(s.charAt(i), 0)+1);
            t_map.put(t.charAt(i), t_map.getOrDefault(t.charAt(i), 0)+1);
        }

        for(Character ch:s_map.keySet()){
            if(s_map.get(ch).intValue()!=t_map.getOrDefault(ch, 0)) return false;
        }
        
        return true;
    }
}
