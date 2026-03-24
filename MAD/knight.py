def get_knight_moves(i, j, rows, cols):
    moves = [
        (i+2, j+1), (i+2, j-1),
        (i-2, j+1), (i-2, j-1),
        (i+1, j+2), (i+1, j-2),
        (i-1, j+2), (i-1, j-2)
    ]
    
    valid_positions = []
    for ni, nj in moves:
        if 0 <= ni < rows and 0 <= nj < cols:
            valid_positions.append((ni, nj))
            
    return valid_positions

def find_min_knight_sum(A):
    rows = len(A)
    cols = len(A[0]) if rows > 0 else 0
    
    min_sum = float('inf')
    best_pair = None
    
    for i in range(rows):
        for j in range(cols):
            neighbors = get_knight_moves(i, j, rows, cols)
            for ni, nj in neighbors:
                current_sum = A[i][j] + A[ni][nj]
                if current_sum < min_sum:
                    min_sum = current_sum
                    best_pair = ((i+1, j+1), (ni+1, nj+1)) 
                    
    return best_pair, min_sum

def main():
    A = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
    ]
    
    print("Ma trận A:")
    for row in A:
        print(row)
        
    best_pair, min_sum = find_min_knight_sum(A)
    
    if best_pair is not None:
        pos1, pos2 = best_pair
        print(f"\nHai vị trí liên kết con mã có tổng nhỏ nhất là: {pos1} và {pos2}")
        print(f"Tổng nhỏ nhất đó là: {min_sum}")
    else:
        print("\nKhông tìm thấy cặp vị trí nào (có thể ma trận quá nhỏ).")

if __name__ == "__main__":
    main()