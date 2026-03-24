def product(M, N):
    result = [[0, 0], 
              [0, 0]]
    
    result[0][0] = M[0][0] * N[0][0] + M[0][1] * N[1][0]
    result[0][1] = M[0][0] * N[0][1] + M[0][1] * N[1][1]
    result[1][0] = M[1][0] * N[0][0] + M[1][1] * N[1][0]
    result[1][1] = M[1][0] * N[0][1] + M[1][1] * N[1][1]
    
    return result

if __name__ == "__main__":
    A = [[1, 3], 
         [2, -1]]
         
    B = [[2, 1], 
         [1, 4]]
         
    print("Kết quả A * B:")
    AB = product(A, B)
    for row in AB:
        print(row)