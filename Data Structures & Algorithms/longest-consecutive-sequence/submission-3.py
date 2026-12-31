class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        long = temp = 1
        nums.sort()
        for i in range(len(nums)-1):
            if nums[i] == nums[i+1]: continue
            elif nums[i] + 1 == nums[i+1]:
                temp += 1
                long = max(long, temp)
            else:
                temp = 1
        return long