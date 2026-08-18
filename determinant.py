A = [[1,5],[6,7]]
i =0
j=0
def minor(A,i,j):
    K=[[a for a in row]for row in A]
    K.pop(i)
    for r in K:
        r.pop(j)
    return K
def det(A):
    n=len(A)
    if n==1:
        return A[0][0]
    else:
        return sum((-1)**j*A[0][j]*det(minor(A,0,j)) for j in range(n))
print(det(A))
