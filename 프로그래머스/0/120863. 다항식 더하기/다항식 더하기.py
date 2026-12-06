def solution(polynomial):
    nums = polynomial.split(' + ')
    xsum = 0
    csum = 0
    
    for num in nums:
        if 'x' in num:
            con = num.replace('x', '')
            xsum += int(con) if con else 1
        else:
            csum += int(num)
            
    res = []
    
    if xsum:
        res.append(f"{xsum}x" if xsum > 1 else 'x')
    if csum:
        res.append(str(csum))
        
    return ' + '.join(res)
            