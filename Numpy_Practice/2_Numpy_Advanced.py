import numpy as np
import time
import sys
import matplotlib.pyplot as plt

#Numpy Array v/s Python List
    #speed
a = [i for i in range(10000000)]
b = [i for i in range(10000000, 20000000)]
c = []

start = time.time()
for i in range(len(a)):
    c.append(a[i] + b[i])
print("Time taken by python lists: ", time.time() - start)

a = np.arange(10000000)
b = np.arange(10000000, 20000000)

start = time.time()
c = a + b
print("Time taken by numpy arrays: ", time.time() - start)

    #memory
a = [i for i in range(10000000)]
b = [i for i in range(10000000, 20000000)]
print(sys.getsizeof(a))
print(sys.getsizeof(b))

a = np.arange(10000000)
b = np.arange(10000000, 20000000, dtype=np.int32)
print(sys.getsizeof(a))
print(sys.getsizeof(b))

    #convenience
#Lists require writing loops to operate, perform operations
#Numpy gives a way simpler syntax

#Advanced Indexing
a = np.arange(24).reshape(6, 4)

    #Fancy Indexing
print(a[[0, 2, 3]]) #1st, 3rd and 4th row
print(a[:,[0, 2, 3]]) #1st, 3rd and 4th col

    #Boolean Indexing
a = np.random.randint(1, 100, 24).reshape(6, 4)
print(a > 50)
print(a[a > 50]) #Masks the matrix 'a > 50' on 'a' returning only the true indexes.

print(a % 2 == 0)
print(a[a % 2 == 0]) #Masks the matrix 'a % 2 == 0' on 'a' returning only the true indexes.

print(a[(a > 50) & (a % 2 == 0)]) #The God :)


#Broadcasting
#The term broadcasting describes how Numpy treats arrays with different shapes during arithmetic operations
#The smaller array is 'boradcast' over the larger array

a = np.arange(6).reshape(2, 3)
b = np.arange(3).reshape(1, 3)

print(a)
print(b)
print(a + b)

#Broadcasting Rules:
    #Rule1: Make the two arrays have the same size
        #If the numbers of dimensions of the two arrays are different, add new dimensions with size 1 to the head of the array with the smaller dimension.
    #Rule2: Make each dimension of the two arrays to be of the same size
        #If the sizes of each dimension of the two arrays do not match, dimensions with size 1 are stretched to the size of the other array.   
        #If there is a dimension whose size is not 1 in either of the two arrays, it cannot be broadcasted, and an error is raised.

#Working with Mathemtical Formulas
    #Sigmoid
def sigmoid(array):
    return 1 / (1 + np.exp(array))

a = np.arange(10)
print(sigmoid(a))

    #Mean Squared Error
def mse(predicted, target):
    return np.mean((predicted - target) ** 2)

target = np.random.randint(1, 500, 50)
predicted = np.random.randint(1, 500, 50)

print(mse(predicted, target))

#Working with missing values
a = np.array([1, 2, 3, np.nan, np.nan, 6])
print(a)
print(np.isnan(a))
print(a[~np.isnan(a)])

#Plotting Graphs
    #2-D Graph
x = np.linspace(-10, 10, 100)
print(x)
y = x
plt.plot(x, y)
plt.show()
x = np.linspace(-10, 10, 100)
print(x)
y = x ** 2
plt.plot(x, y)
plt.show()

