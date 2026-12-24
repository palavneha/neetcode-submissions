class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for n in strs:
            length=str(len(n))
            sen=length+"#"+n
            res+=sen
        return res

    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i < len(s):
            j=i
            while s[j]!="#":
                j+=1
            length=int(s[i:j])
            sen=s[j+1:j+1+length]
            i=j+1+length
            res.append(sen)
        return res