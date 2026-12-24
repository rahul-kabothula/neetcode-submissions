class Solution {
    public boolean hasDuplicate(int[] nums) {
        int size = nums.length;
        Set<Integer> set = new HashSet<>();

        for(int i=0; i<size; i++) set.add(nums[i]);

        if(set.size()==size) return false;
        return true;
    }
}