class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest_count = 0

        while len(nums) > 0:
            curr_count = 1
            
            curr_val = nums.pop()
            temp = curr_val - 1

            while temp in nums:
                nums.remove(temp)
                curr_count += 1
                temp -= 1
            
            temp = curr_val + 1
            
            while temp in nums:
                nums.remove(temp)
                curr_count += 1
                temp += 1
            
            if curr_count > longest_count:
                longest_count = curr_count
        
        return longest_count