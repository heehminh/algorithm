import math 

def solution(s):
    if len(s) % 2 == 0:
        idx = (len(s)-1) / 2
        si = int(idx)
        ei = int(math.ceil(idx))
        return s[si:ei+1]
        
    else: 
        idx =  int(len(s) // 2)
        return s[idx]