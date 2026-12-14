import typing

class Solution:
    def findMaxConsecutiveOnes(self, nums: typing.List[int]) -> int:
        # Initialize the maximum count and current count of consecutive ones
        max_count=0
        count=0

        for n in nums:
           
            if (n):
                count+=1
                if(count>max_count):
                    max_count = count
            else:
                count=0
                
        return max_count




        
        