def square_matrix_of_n(n):
    row = " ".join([str(n)] * n)
    return "\n".join([row] * n)
n = int(input())
print(square_matrix_of_n(n))