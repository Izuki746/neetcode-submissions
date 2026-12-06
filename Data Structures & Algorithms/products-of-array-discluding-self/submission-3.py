class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # ret = []
        # for i in range(len(nums)):
        #     mul = 1
        #     for j in range(len(nums)):
        #         if i == j:
        #             continue
        #         else:
        #             mul *= nums[j]
        #     ret.append(mul)
        # return ret
        
        ret = [1] * len(nums)
        prefix = 1
        suffix = 1

        for i in range(len(nums)):
            ret[i] = prefix
            prefix *= nums[i]

        for i in range(len(nums) - 1, -1, -1):
            ret[i] = ret[i] * suffix
            suffix *= nums[i]
        
        return ret


