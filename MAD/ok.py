def get_knight_moves(i, j, n_rows=8, n_cols=8):
    moves = [
        (i+2, j+1), (i+2, j-1),
        (i-2, j+1), (i-2, j-1),
        (i+1, j+2), (i+1, j-2),
        (i-1, j+2), (i-1, j-2)
    ]
    
    valid_positions = []
    
    for x, y in moves:
        if 1 <= x <= n_rows and 1 <= y <= n_cols:
            valid_positions.append((x, y))
            
    return valid_positions

def main():
    rows, cols = 8, 8
    
    pos_i, pos_j = 1, 1
    result1 = get_knight_moves(pos_i, pos_j, rows, cols)
    print(f"Từ vị trí ({pos_i}, {pos_j}), con mã có thể đi đến:")
    print(result1)  
    print("-" * 30)
    
    pos_i, pos_j = 4, 4
    result2 = get_knight_moves(pos_i, pos_j, rows, cols)
    print(f"Từ vị trí ({pos_i}, {pos_j}), con mã có thể đi đến:")
    print(result2)  
if __name__ == "__main__":
    main()