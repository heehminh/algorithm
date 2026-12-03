def solution(park, routes):
    answer = []
    
    d = {'N': [-1, 0], 'S': [1, 0], 'W': [0, -1], 'E': [0, 1]}
    C = len(park)
    R = len(park[0])
    
    ci, cj = 0, 0
    
    def is_valid_coord(y, x):
        return 0 <= y < C and 0 <= x < R 
    
    for i in range(C):
        for j in range(R):
            if park[i][j] == 'S':
                ci, cj = i, j 
    
    for route in routes:
        rd, rn = route.split(" ")
        rn = int(rn)
        
        isOk = True 
        ni, nj = ci, cj 
        
        for k in range(rn):
            ti = ni + d[rd][0] 
            tj = nj + d[rd][1]
            
            if is_valid_coord(ti, tj) and park[ti][tj] != 'X':
                ni, nj = ti, tj 
            else:
                isOk = False 
                break 
        
        if isOk:
            ci, cj = ni, nj 
            
    return [ci, cj]

# 방향 - N S W E 
# S: 시작지점 O: 이동가능 X: 장애물 
