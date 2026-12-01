import math

def solution(n, m):
    res = []
    res.append(math.gcd(n, m))
    res.append(math.lcm(n, m))
    
    return res