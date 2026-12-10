class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        list = []
        for i in range(len(nums)):
            product = 1
            for j in range(len(nums)):
                if i != j:
                    product *= nums[j]
            list.append(product)
        return list
                

