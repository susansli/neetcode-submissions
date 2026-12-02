class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest_seq = set()
        temp_seq = set()

        while len(nums) > 0:
            curr_val = nums.pop()
            temp = curr_val
            prefix = False
            suffix = False

            while not prefix:
                temp -= 1
                if temp in nums:
                    nums.remove(temp)
                    temp_seq.add(temp)
                else:
                    prefix = True
            
            temp = curr_val
            
            while not suffix:
                temp += 1
                if temp in nums:
                    nums.remove(temp)
                    temp_seq.add(temp)
                else:
                    suffix = True
                    
            temp_seq.add(curr_val)
            
            if len(temp_seq) > len(longest_seq):
                longest_seq.clear()
                longest_seq.update(temp_seq)
            
            temp_seq.clear()
        
        return len(longest_seq)