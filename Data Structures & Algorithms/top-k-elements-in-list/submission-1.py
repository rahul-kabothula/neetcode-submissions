class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = defaultdict(list)
        ans = []

        nums = sorted(nums)
        initial = nums[0]
        freq = 0

        # Finding the frequency
        for i, n in enumerate(nums):
            if n == initial:
                freq +=1
            else:
                freq_map[freq].append(initial)
                initial = n
                freq = 1
        freq_map[freq].append(initial)

        freq_heap = [-n for n in list(freq_map.keys())]
        heapq.heapify(freq_heap)
        
        # print([-n for n in list(freq_map.keys())])
        # print(freq_map.values())
        # print(freq_heap)
        
        while k>0:
            same_freq_ele = heapq.heappop(freq_heap)
            # print(same_freq_ele)
            ans+=(freq_map[-same_freq_ele])
            k -= len(freq_map[-same_freq_ele])
        
        return ans
