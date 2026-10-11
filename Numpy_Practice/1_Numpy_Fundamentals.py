import numpy as np

#Creating Numpy Arrays

arr_1D = np.array([1, 2, 3])#(Vector)
print(arr_1D)

arr_2D = np.array([[1, 2, 3], [4, 5, 6]])#(Matrix)
print(arr_2D)

arr_3D = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])#(Tensor)
print(arr_3D)

#dtype
arr_float = np.array([1, 2, 3], dtype=float) 
arr_boolean = np.array([1, 0, 1, 2], dtype=bool)
arr_complex = np.array([1, 2, 3], dtype=complex)

#arange
arr_arange = np.arange(1, 11) 
print(arr_arange)
arr_arange = np.arange(1, 11, 2)
print(arr_arange)

#reshape
arr_reshape = np.arange(1, 13).reshape(2, 6)
print(arr_reshape)
arr_reshape = np.arange(1, 13).reshape(6, 2)
print(arr_reshape)
arr_reshape = np.arange(1, 13).reshape(2, 2, 3)
print(arr_reshape)

#np.ones & np.zeros
arr_ones = np.ones(3)
print(arr_ones)
arr_ones = np.ones((3, 4))
print(arr_ones)
arr_ones = np.ones((3, 4, 2))
print(arr_ones)
arr_zeros = np.zeros(3)
print(arr_zeros)
arr_zeros = np.zeros((3, 4))
print(arr_zeros)
arr_zeros = np.zeros((3, 4, 2))
print(arr_zeros)

#np.random
arr_random = np.random.random(3)
print(arr_random)
arr_random = np.random.random((3, 4))
print(arr_random)
arr_random = np.random.random((3, 4, 2))
print(arr_random)

#np.linspace
arr_linspace = np.linspace(-10, 10, 10)
print(arr_linspace)

#np.identity
arr_identity = np.identity(3)
print(arr_identity)