class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        seen = set()
        res = []
        nums.sort()
        for i in range(0, len(nums)-2):
            l, r = i+1, len(nums)-1
            while l < r:
                val = nums[i] + nums[l] + nums[r]
                if (nums[i],nums[l],nums[r]) in seen:
                    l += 1
                elif val == 0: 
                    res.append([nums[i],nums[l],nums[r]])
                    seen.add((nums[i],nums[l],nums[r]))
                    l += 1
                elif val < 0: l += 1
                elif val > 0: r -= 1
        return res