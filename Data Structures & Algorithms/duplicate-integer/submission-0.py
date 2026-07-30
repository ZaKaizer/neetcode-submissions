class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        occurance = {}
        for i in nums:
            if i in occurance:
                occurance[i] += 1
                return True
            else:
                occurance[i] = 1
        return False
        