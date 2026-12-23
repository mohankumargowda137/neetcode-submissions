class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        pointer = 0
        for i in range(0,len(nums)):
            if nums[i] == val:
                continue
            nums[pointer] = nums[i]
            pointer += 1

        return pointer