class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        total_prod = 1
        zeroes = 0

        # calculate total product
        for num in nums:
            if num != 0:
                total_prod *= num
            if num == 0:
                zeroes += 1
        
        # populate prod except self list
        output = list()
        for _ in range(len(nums)):
            output.append(total_prod)

        # divide
        for i in range(len(nums)):
            # if there is 1 zero in nums, then all elems are 0 except it
            if zeroes == 1:
                if nums[i] != 0:
                    output[i] = 0
            # more than 1 zero and all products would == 0
            elif zeroes > 1:
                output[i] = 0
            # if no zeroes then we can just divide
            else:
                output[i] = int(output[i] / nums[i])
        
        return output
