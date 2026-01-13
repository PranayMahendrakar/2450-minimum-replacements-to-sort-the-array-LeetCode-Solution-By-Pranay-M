class Solution:
    def minimumReplacement(self, nums: List[int]) -> int:
        n = len(nums)
        operations = 0
        prev = nums[-1]  # Start from the end
        
        for i in range(n - 2, -1, -1):
            if nums[i] > prev:
                # Need to split nums[i] into parts all <= prev
                parts = (nums[i] + prev - 1) // prev  # Ceiling division
                operations += parts - 1
                prev = nums[i] // parts  # Smallest part becomes the new limit
            else:
                prev = nums[i]
        
        return operations