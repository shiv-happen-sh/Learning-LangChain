import numpy as np
import time
import sys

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

