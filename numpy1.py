import numpy as np



matris= np.array([
[1,2,3],
[4,5,6]
])
print(matris.reshape(3,2))
print(matris[1,2])
print(matris.T)
print(matris.ndim),print(matris.shape),print(matris.size),print(matris.dtype)