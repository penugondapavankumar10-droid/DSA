class Solution:
    def romanToInt(self, s: str) -> int:
        I, V, X, L, C, D, M = 1, 5, 10, 50, 100, 500, 1000
        s = list(s)
        res = 0
        i = 0
        while i < len(s):
            if s[i] == 'I':
                if i + 1 < len(s) and s[i + 1] == 'V':
                    res += (V - I)
                    i += 2
                    continue
                elif i + 1 < len(s) and s[i + 1] == 'X':
                    res += (X - I)
                    i += 2
                    continue
                else:
                    res += I
            elif s[i] == 'V':
                res += V
            elif s[i] == 'X':
                if i + 1 < len(s) and s[i + 1] == 'L':
                    res += (L - X)
                    i += 2
                    continue
                elif i + 1 < len(s) and s[i + 1] == 'C':
                    res += (C - X)
                    i += 2
                    continue
                else:
                    res += X
            elif s[i] == 'L':
                res += L
            elif s[i] == 'C':
                if i + 1 < len(s) and s[i + 1] == 'D':
                    res += (D - C)
                    i += 2
                    continue
                elif i + 1 < len(s) and s[i + 1] == 'M':
                    res += (M - C)
                    i += 2
                    continue
                else:
                    res += C
            elif s[i] == 'D':
                res += D
            elif s[i] == 'M':
                res += M
            i += 1
        return res