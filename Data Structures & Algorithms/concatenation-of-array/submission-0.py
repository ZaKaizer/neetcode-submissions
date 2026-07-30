class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = nums.copy()
        temp =[]
        for i in range(len(nums),(2*len(nums))):
            ans.append(nums[i-len(nums)])
        return ans