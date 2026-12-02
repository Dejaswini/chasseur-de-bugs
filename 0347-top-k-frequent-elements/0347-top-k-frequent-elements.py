class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq={}
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        
        l=[]
        for i in range(k):
            mk=None
            mv=float('-inf')
            for key,value in freq.items():
                if value>mv:
                    mv=value
                    mk=key
                    print(mv,mk)
            if mk is not None:

                l.append(mk)
                del freq[mk]
                    
                
        return l


        
        