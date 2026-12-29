class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            x=nums[i]
            y=target - x
            if y in nums:
                z=nums.index(y)
                if i==z:
                    continue
                return i,z