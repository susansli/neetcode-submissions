class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest_count = 0
        curr_count = 1

        while len(nums) > 0:
            curr_val = nums.pop()
            temp = curr_val
            prefix = False
            suffix = False

            while not prefix:
                temp -= 1
                if temp in nums:
                    nums.remove(temp)
                    curr_count += 1
                else:
                    prefix = True
            
            temp = curr_val
            
            while not suffix:
                temp += 1
                if temp in nums:
                    nums.remove(temp)
                    curr_count += 1
                else:
                    suffix = True
            
            if curr_count > longest_count:
                longest_count = curr_count
            
            curr_count = 1
        
        return longest_count