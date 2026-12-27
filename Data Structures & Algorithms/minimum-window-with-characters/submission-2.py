class Solution:
    def minWindow(self, s: str, t: str) -> str:

        m1={}
        m2={}
        ans=len(s)+1
        str=""
        for w in t:
            m1[w]=m1.get(w,0)+1
        required=len(m1.keys())
        l=0
        for r in range(len(s)):
            m2[s[r]]=m2.get(s[r],0)+1
            if s[r] in t:
                if m2[s[r]]==m1[s[r]]:
                    required-=1
            while required==0:
                
                if r-l+1<ans:
                    ans=r-l+1
                    str=s[l:r+1]
                m2[s[l]]-=1
                if s[l] in m1:
                    if m2[s[l]]<m1[s[l]]:
                        required+=1
                l+=1
        return str
        