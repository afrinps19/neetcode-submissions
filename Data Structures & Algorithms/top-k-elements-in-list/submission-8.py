class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for i in nums:
            count[i]=1+count.get(i,0)
        res=[]
        for num,c in count.items():
            res.append([c,num])
        res.sort()
        arr=[]
        while len(arr)<k:
            arr.append(res.pop()[1])
        return arr    