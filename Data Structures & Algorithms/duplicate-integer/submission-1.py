class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        occurance = set(nums)
        if len(nums) == len(occurance):
            return False
        else:
            return True
        