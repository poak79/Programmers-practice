def solution(s, n):
    answer = ''
    res = ''
    for ch in s:
        if ch == ' ':
            res += ' '
        elif ch.isupper():
            res += chr((ord(ch) - ord('A') + n) % 26 + ord('A'))
        else:
            res += chr((ord(ch) - ord('a') + n) % 26 + ord('a'))
    
    return res