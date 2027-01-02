class Solution:
    def secondHighest(self, s: str) -> int:
        num=[]
        for i in s:
            if i in '1234567890':
                n=int(i)
                if n not in num:
                    num.append(n)
        num=list(set(num))
        num.sort()
        if len(num)<=1:
            return -1
        else:
            return num[-2]
            