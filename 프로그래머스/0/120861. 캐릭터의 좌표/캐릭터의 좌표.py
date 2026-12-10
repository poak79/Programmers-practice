def solution(keyinput, board):
    x, y = 0, 0
    max_x, max_y = board[0] // 2, board[1] // 2
    
    for c in keyinput:
        if c == "left" and x > -max_x:
            x -= 1
        elif c == "right" and x < max_x:
            x += 1
        elif c == "up" and y < max_y:
            y += 1
        elif c == "down" and y > -max_y:
            y -= 1
            
    return [x, y]