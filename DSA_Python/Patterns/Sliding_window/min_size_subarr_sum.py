#min size subarr sum
import typing

#ok so in short what we do i at every index we check if the sum > target if it is so then we update min lenght ? tell in easy words the logics 
# In easy words: we keep adding numbers to the current sum until it reaches or exceeds the target. Once it does, we check if the current subarray length is smaller than the minimum length found so far. Then, we remove numbers from the start of the subarray to see if we can get an even smaller subarray that still meets the target. We repeat this process until we have checked all possible subarrays.

class Solution:
    def minSubArrayLen(self, target: int, nums: typing.List[int]) -> int: #explain this function syntax: it takes an integer target and a list of integers nums, and returns an integer representing the minimum length of a contiguous subarray whose sum is at least target
         #returns the length of the smallest contiguous subarray whose sum is greater than or equal to the target
        # Initialize the minimum length to a large value and the current sum to 0 why: because we want to find the minimum length, so we start with infinity and update it as we find valid subarrays. The current sum starts at 0 because we haven't added any elements yet.
        min_length = float('inf')
        current_sum = 0
        start = 0

        for end in range(len(nums)):
            current_sum += nums[end]
            while current_sum >= target:
                min_length = min(min_length, end - start + 1)
                current_sum -= nums[start]
                start += 1

        return 0 if min_length == float('inf') else min_length