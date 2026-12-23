def solution(nums):
    res = list(set(nums))
    
    com = len(nums)/2
    
    if len(res) <= com:
        return len(res)
    else:
        return com