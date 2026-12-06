class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxLength = 0
        nums = set(nums)
        for num in nums:
            length = 0
            if num -1 not in nums:
                while num in nums:
                    num+=1
                    length+=1
                if length > maxLength:
                    maxLength = length
            else: 
                continue
            
        return maxLength
