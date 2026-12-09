def solution(sides):
    res = 0
    a = min(sides)
    b = max(sides)
    
    for _ in range(b-a, b):
        res += 1
    
    for _ in range(b+1, a+b):
        res += 1
        
    return res