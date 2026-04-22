def pascal (n):
    triangle = [[0 for _ in range(n)] for _ in range(n)]
    row = ""
    for i in range(n-1):
        triangle[i][0] = 1
        row += str(triangle[i][0]) + " "
        for j in range(i):
            triangle[i+1][j+1] = triangle[i][j] + triangle[i][j+1]
            row += str(triangle[i+1][j+1]) + " "
        print(str(row).center(n*2)) 
        row = ""
        print()
    #return triangle

pascal(9)