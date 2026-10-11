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


#Array Attributes

#dim & shape
a1 = np.arange(1, 13).reshape(12)#dimensions = 1, shape = (12)
print(a1)
a1_dim = np.ndim(a1)
print(a1_dim)
a1_shape = np.shape(a1)
print(a1_shape)
a2 = np.arange(1, 13).reshape(2, 6)#dimensions = 2, shape = (2, 6)
print(a2)
a2_dim = np.ndim(a2)
print(a2_dim)
a2_shape = np.shape(a2)
print(a2_shape)
a3 = np.arange(1, 13).reshape(2, 2, 3)#dimensions = 3, shape = (2, 2, 3)
print(a3)
a3_dim = np.ndim(a3)
print(a3_dim)
a3_shape = np.shape(a3)
print(a3_shape)

#itemsize
a4 = np.array([1, 2, 3], dtype=bool)
a4_size = a4.itemsize
print(a4_size)
a5 = np.array([1, 2, 3], dtype=int)
a5_size = a5.itemsize
print(a5_size)
a6 = np.array([1, 2, 3],dtype=complex)
a6_size = a6.itemsize
print(a6_size)

#dtype
print(a1.dtype)
print(a2.dtype)
print(a3.dtype)
print(a4.dtype)
print(a5.dtype)
print(a6.dtype)


#Changing Datatype

#astype
print(a1.itemsize, " = a1_old_itemsize")
a1 = a1.astype(np.int16)
print(a1.itemsize, " = a1_new_itemsize")
print(a2.itemsize, " = a2_old_itemsize")
a2 = a2.astype(np.int32)
print(a2.itemsize, " = a2_new_itemsize")
print(a3.itemsize, " = a3_old_itemsize")
a3 = a3.astype(np.float64)
print(a3.itemsize, " = a3_new_itemsize")


#Array Operations

a1 = np.arange(12).reshape(3, 4)
a2 = np.arange(12, 24).reshape(3, 4)
print(a1)
print(a2)

#Scalar Operations:
    #Arithmetic Operations
print(a1 + 2)
print(a1 - 2)
print(a1 * 2)
print(a1 / 2)
print(a1 % 2)
print(a1 ** 2)

    #Relational Operations
print(a2 == 15)
print(a2 > 15)
print(a2 < 15)

#Vector Operations:
    #Arithmetic Operations
print(a1 + a2)
print(a1 - a2)
print(a1 * a2)
print(a1 / a2)
print(a1 % a2)
print(a1 ** a2)

#Array Functions
a1 = np.random.random((3, 3))
print(a1)

#Round
a1 = np.round(a1 * 100)
print(a1)

#Max, Min, Sum, Product (Whole Tensor)
print(np.max(a1))
print(np.min(a1))
print(np.sum(a1))
print(np.prod(a1))

#Max, Min, Sum, Product (Individual Row/Col) 
#[Col -> 0, Row -> 1]
print(np.max(a1, axis=0)) 
print(np.max(a1, axis=1))
print(np.min(a1, axis=0))
print(np.min(a1, axis=1))
print(np.sum(a1, axis=0))
print(np.sum(a1, axis=1))
print(np.prod(a1, axis=0))
print(np.prod(a1, axis=1))

#Mean, Median, Standard Deviation, Variance (Whole Tensor)
print(np.mean(a1))
print(np.median(a1))
print(np.std(a1))
print(np.var(a1))

#Mean, Median, Standard Deviation, Variance (Individual Row/Col)
#[Col -> 0, Row -> 1]
print(np.mean(a1, axis=0))
print(np.mean(a1, axis=1))
print(np.median(a1, axis=0))
print(np.median(a1, axis=1))
print(np.std(a1, axis=0))
print(np.std(a1, axis=1))
print(np.var(a1, axis=1))
print(np.var(a1, axis=0))

#Dot Product
a1 = np.arange(12).reshape(3, 4)
a2 = np.arange(12, 24).reshape(4, 3)
print(a1)
print(a2)

a3 = np.dot(a1, a2)
print(a3)

#Log and Exponents
print(np.log(a1))

#Round, Floor, Ceil
print(np.round(np.random.random((2, 3)) * 100))
print(np.floor(np.random.random((2, 3)) * 100))
print(np.ceil(np.random.random((2, 3)) * 100))

#Indexing and Slicing
a1 = np.arange(1, 13)
a2 = np.arange(1, 13).reshape(3, 4)
a3 = np.arange(27).reshape(3, 3, 3)
    #Indexing
print(a1[0])
print(a2[0, 0])
print(a3[0, 1, 1])
    #Slicing
print(a1[2:5])
print(a2[0:2, 1:3])
print(a3[0, :, 1:])
print(a2[::2, ::3]) #Corners of a 2-D Matrix
print(a3[1:2, :, :])
print(a3[:, ::2, ::2]) #Corners of a 3-D Matrix


#Iterating
for i in a1:
    print(i) #Prints a single item
for i in a2: 
    print(i) #Prints a single 1-D Array
for i in np.nditer(a2):
    print(i)
for i in a3:
    print(i) #Prints a single 2-D Array
for i in np.nditer(a3):
    print(i)


#Reshaping
    #Transpose
print(a2)
print(a2.transpose()) # or print(a2.T)
    #Ravel
print(a2.ravel())
print(a3.ravel())

#Stacking
a1 = np.arange(12).reshape(3, 4)
a2 = np.arange(12, 24).reshape(3, 4)
    #Horizontal Stacking
a4 = np.hstack((a1, a2))
print(a4)
a4 = np.hstack((a1, a2, a1))
print(a4)
    #Vertical Stacking
a4 = np.vstack((a1, a2))
print(a4)
a4 = np.vstack((a1, a2, a1))
print(a4)

#Splitting
print(a4)
    #Horizontal Splitting
print(np.hsplit(a4, 2))
print(np.hsplit(a4, 4))
    #Vertical Splitting
print(np.vsplit(a4, 3))
print(np.vsplit(a4, 9))






