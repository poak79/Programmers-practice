def solution(score):
    res = []
    for a, b in score:
        res.append((a + b) / 2)
        
    rank = sorted(res, reverse=True)        
    return [rank.index(x) + 1 for x in res]