import math 

def solution(k, d):
    answer = 0
    
    for x in range(0, d+1, k):
        y2 = d**2 - x**2 
        y = math.isqrt(y2) // k 
        answer += y+1 
        
    return answer