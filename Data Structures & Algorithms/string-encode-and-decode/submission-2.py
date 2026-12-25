class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for n in strs:
            length=len(n)
            res+=str(length)+"#"+n
        return res

    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i< len(s):
            j=i
            while s[j] != "#":
                j+=1
            length=int(s[i:j])
            ans=s[j+1:j+1+length]
            res.append(ans)
            i=j+1+length
        return list(res)
                                
