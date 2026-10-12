import numpy as np

a = np.random.randint(1, 100, 15)
print(a)
b = np.random.randint(1, 100, 24).reshape(6, 4)
print(b)
c = np.random.randint(1, 100, 6).reshape(2, 3)
print(c)
d = np.random.randint(1, 100, 6).reshape(2, 3)
print(d)

#np.sort
print(np.sort(a))
print(np.sort(b)) #Row-wise sort
print(np.sort(b, axis=0)) #Col-wise sort
print(np.sort(b, axis=0)[::-1]) #Descending Order

#np.append
print(np.append(a, 4))
print(np.append(b, 200))
print(np.append(b, (np.ones((b.shape[0], 1))), axis=1)) #Row-wise append (Added an element in every row)
print(np.append(b, (np.ones((1, b.shape[1]))), axis=0)) #Col-wise append (Added an element in each column)

#np.concatenate
print(np.concatenate((c, d), axis=0)) #Col-wise concatenation (Concatenated to columns)
print(np.concatenate((c, d), axis=1)) #Row-wise concatenation (Concatenated to rows)

#np.unique
print(np.unique(a)) #Removes the duplicate values
print(np.unique(b))

#np.expand_dims 
print(np.expand_dims(a, axis=0)) #Col-wise expansion
print(np.expand_dims(a, axis=1)) #Row-wise expansion

#np.where
print(np.where(a > 80))
print(a)
print(np.where(a > 50, 0, 1)) #np.where(condition, true then what?, false then what?)

#np.argmax
print(np.argmax(a))
print(b)
print(np.argmax(b, axis=0)) #index of max element column-wise
print(np.argmax(b, axis=1)) #index of max element row-wise

#np.argin
print(np.argmin(a))
print(b)
print(np.argmin(b, axis=0)) #index of min element column-wise
print(np.argmin(b, axis=1)) #index of min element row-wise

#np.cumsum
print(np.cumsum(a))
print(np.cumsum(b, axis=0)) #col-wise cumsum
print(np.cumsum(b, axis=1)) #row-wise cumsum

#np.cumprod
print(np.cumprod(a))
print(np.cumprod(b, axis=0)) #col-wise cumprod
print(np.cumprod(b, axis=1)) #row-wise cumprod

#np.percentile
print(np.percentile(a, 90))
print(np.percentile(b, 99)) #Over all the elements
print(np.percentile(b, 99, axis=0)) #col-wise percentile
print(np.percentile(b, 99, axis=1)) #row-wise percentile
#percentile = 100 means max element
#percentile = 0 means min element
#percentile = 50 means median 

#np.histogram
print(np.histogram(a, bins=np.arange(0, 101, 10)))

#np.corrcoef
salary = np.array([20000, 40000, 25000, 35000, 60000])
experience = np.array([1, 3, 2, 4, 2])
print(np.corrcoef(salary, experience))

#np.isin
print(np.isin(a, b)) #True if b has that item, else false

#np.flip
print(a)
print(np.flip(a))
print(b)
print(np.flip(b)) #flip both col and row
print(np.flip(b, axis=0)) #col-wise flip
print(np.flip(b, axis=1)) #row-wise flip

#np.put (It does permanent changes in the array itself)
np.put(a, [0, 1], [110, 34])
print(a) #That's why we can't directly print the new array by performing operation inside the print function as it will just return none

#np.delete (It doesn't do permanent changes)
print(a)
print(np.delete(a, 0)) #Deletes the first item
print(np.delete(a, [0, 2, 4])) #Deletes the first, third and fifth item

#Set Functions
m = np.array([1, 2, 3, 4, 5])
n = np.array([6, 7, 8, 9, 10, 3, 4])
    #np.union1d
print(np.union1d(m, n))
    #np.intersect1d
print(np.intersect1d(m, n))
    #np.setdiff1d
print(np.setdiff1d(m, n))
print(np.setdiff1d(n, m))
    #np.setxor1d
print(np.setxor1d(m, n)) #Removes the common elements in m and n (Union - Intersection)
    #np.in1d
print(np.in1d(m, n)) #Deprecated now, use isin instead

#np.clip
print(a)
print(np.clip(a, a_min = 25, a_max = 75))
