# Without NumPy
A = [[1,2,3],[4,5,6],[7,8,9]]
B = [[9,8,7],[6,5,4],[3,2,1]]
add = [[A[i][j]+B[i][j] for j in range(3)] for i in range(3)]
print("Addition:", add)

# With NumPy
import numpy as np
A = np.array([[1,2,3],[4,5,6],[7,8,9]])
B = np.array([[9,8,7],[6,5,4],[3,2,1]])
print("Addition:\n", A+B)
print("Subtraction:\n", A-B)
print("Multiplication:\n", A@B)
print("Transpose:\n", A.T)
print("This program is written by Soumil Marwah-0231BCA042")