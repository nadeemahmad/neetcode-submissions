class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        state = {}

        for index, current in enumerate(nums):
            diff = target - current
            if diff in state:
                return [state[diff], index]
            else:
                state[current] = index
        
        return []
        