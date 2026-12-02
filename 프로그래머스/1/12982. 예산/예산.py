def solution(d, budget):
    res = 0
    d.sort()
    
    for i in d:
        if budget >= i:
            budget -= i
            res += 1
        else:
            break
            
    return res