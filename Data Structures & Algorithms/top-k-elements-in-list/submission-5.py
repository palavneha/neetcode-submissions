class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for n in nums:
            count[n]=1+count.get(n,0)
        freq=[[]for i in range(len(nums)+1)]
        for n, c in count.items():
            freq[c].append(n)
        res=[]
        for n in range (len(freq)-1,-1,-1):
            for i in range(len(freq[n])-1,-1,-1):
                res.append(freq[n][i])
                if len(res)==k:
                    return res
            