class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        res,maxcount = 0,0
        count = defaultdict(int)

        for num in nums:
            count[num] +=1
            if maxcount < count[num]:
                res = num 
                maxcount = count[num]

        return res