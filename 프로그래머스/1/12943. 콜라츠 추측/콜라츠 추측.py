def solution(n):
    res = 0
    while n != 1:
        if res >= 500:
            return -1
        else:
            if n % 2 == 0:
                n = n // 2
            else:
                n = (n * 3) + 1
        res += 1
            
    return res