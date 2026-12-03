def solution(sizes):
    mw = 0
    mh = 0
    for w, h in sizes:
        w, h = max(w, h), min(w, h)
        mw = max(mw, w)
        mh = max(mh, h)
        
    return mw * mh