class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = defaultdict(list)
        for i in range(len(nums)):
            hashmap[nums[i]].append(i)
            if target - nums[i] in hashmap:
                pair1 = target - nums[i]
                pair2 = nums[i]
    
        if len(hashmap[pair1]) == 1:
            result = [hashmap[pair1][0], hashmap[pair2][0]]
            result.sort()
            return result
        else:
            return hashmap[pair1]
            

            
            


        

            