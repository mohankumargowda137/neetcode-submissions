class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        count = 1
        p = 0
        for i in range(1,len(nums)):
            if nums[i] != nums[p]:
                count = count + 1
                p = p + 1
                nums[p] = nums[i]
                
        return count