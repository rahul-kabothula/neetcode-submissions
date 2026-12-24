class Solution {
    public boolean hasDuplicate(int[] nums) {
        int size = nums.length;
        Map<Integer, Integer> map = new HashMap<>(size);

        // for(int i=0; i<size; i++) map.put(nums[i], 0);

        for(int i=0; i<size; i++){
            if(map.get(nums[i])==null) map.put(nums[i], 1);
            else return true;
        }

        return false;
    }
}