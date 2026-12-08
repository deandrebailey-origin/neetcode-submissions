class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        total = 1
        zeroes = 0

        for n in nums:
            
            if n == 0:
                zeroes += 1
            else:
                total *= n

        if zeroes > 1:
            return [0] * len(nums)
            
        res = [0] * len(nums)
        
        for i in range(len(nums)):
            if zeroes == 1:
                if nums[i] == 0:
                    res[i] = total
                else:
                    res[i] = 0
            else:
                res[i] = int(total / nums[i])

        return res
            
            
