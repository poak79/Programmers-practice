def solution(a):
    if (a[2] - a[1]) == (a[1] - a[0]):
        return a[-1] + (a[1] - a[0])
    else:
        return a[-1] * ((a[2] - a[1]) // (a[1] - a[0]))
    