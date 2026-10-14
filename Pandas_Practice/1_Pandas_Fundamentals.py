import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#Pandas is a fast, powerful, flexible and   easy to use open source data analysis and manipulation tool, built on top of Python

#Pandas Series - Basically a column in a table, it's a 1D array holding data of any type

#Series from Lists
    #String series
country = ['India', 'USA', 'Nepal', 'Russia', 'China']
print(pd.Series(country))
    #Int series
runs = [34, 54, 6, 53, 46, 1]
print(pd.Series(runs))
    #Custom Index
marks = [89, 79, 68, 56]
subject = ['maths', 'english', 'AI/ML', 'Hindi']
print(pd.Series(marks, index=subject))
    #Setting a name
marks = pd.Series(marks, index=subject, name='My Marks')
print(marks)

#Series from dictionary
marks = {
    'maths': 67,
    'english': 78,
    'AI/ML': 56,
    'Hindi': 89
}

marks_series = pd.Series(marks, name = "My Marks")
print(marks_series)

#Series Attributes
    #size
print(marks_series.size) 
    #isunique
print(marks_series.is_unique)
    #index
print(marks_series.index)
    #values
print(marks_series.values )

#Series using read_csv
    #with one column
subs_gained = pd.read_csv(r'Pandas_Practice\subscribers_gained.csv')
print(subs_gained)
print(type(subs_gained)) #Still a DataFrame
subs_gained = pd.read_csv(r'Pandas_Practice\subscribers_gained.csv').squeeze("columns") 
print(subs_gained) #.squeeze("columns") turns it into a series
print(type(subs_gained))

runs = pd.read_csv(r'Pandas_Practice\kohli_ipl.csv', index_col='match_no').squeeze("columns")
print(runs)

movies = pd.read_csv(r'Pandas_Practice\bollywood.csv', index_col='movie').squeeze("columns")
print(movies)

#Series Methods
    #head and tail
print(subs_gained.head(5)) #First 5 rows
print(subs_gained.tail(5)) #Last 5 rows
    #sample
print(subs_gained.sample(2)) #2 Random rows
    #value_counts
print(movies.value_counts()) #Frequency of non-index values
    #sort_values
print(runs.sort_values()) #Sorts non-index values in ascending order
print(runs.sort_values(ascending=False)) #Sorts non-index values in ascending order
print(runs.sort_values(ascending=False).head(1).values[0]) #Max runs scored by VK :), not using [0] gives a numpy array, thus we extract the first value from it by [0]
runs.sort_values(ascending=True, inplace=True) #Inplace=True changes the series itself and thus return none
print(runs)
    #sort_index (INDEX VALUES CAN BE SAME IN A SERIES UNLIKE PYTHON DICTIONARY)
print(runs.sort_index()) #Sorts index values in ascending order
print(movies.sort_index())

#Mathematical Methods
    #count
print(runs.count()) #Size counts nan values as well, count doesn't
    #sum
print(subs_gained.sum())
    #product
print(subs_gained.prod())
    #mean
print(subs_gained.mean())
    #median
print(runs.median())
    #mode
print(movies.mode())
    #standard deviation
print(subs_gained.std())
    #variance
print(subs_gained.var())
    #min/max
print(subs_gained.min())
print(subs_gained.max())
    #describe
print(runs.describe())

#Series Indexing
x = pd.Series([12, 13, 14, 35, 46, 57, 58, 79, 9])
print(x[0], x[1]) 

#slicing
print(runs[5:16]) #remember that the runs series is sorted bcz of the permanent change done by the sort_value function
print(runs.sort_index()[5:16]) #original series sorted by index

#negative slicing
print(runs.sort_index()[-5:])

#fancy indexing
print(runs[[1, 3, 4, 5]])
#fancy indexing using labels
print(movies['Zokkomon'])

#Editing Series
    #using indexing
marks_series['english'] = 100 #This edits the marks of english
print(marks_series)
    #if no index exists then
marks_series[1] = 100 #This adds a new index namely 1
print(marks_series)
    #uisng slicing
runs[2:4] = [100, 100]
print(runs)
    #using fancy indexing
runs[[1, 2, 4]] = [100, 90, 9]
print(runs[[1, 2, 4]])

#Series with python Functionalities
    #len/type/dir/sorted/max/min
print(len(subs_gained))
print(dir(subs_gained))
print(max(subs_gained))
print(min(subs_gained))
print(sorted(subs_gained))

#type conversion
print(list(marks_series))
print(dict(marks_series))

#membership operator
print('Zokkomon' in movies) #checks whether the index is in the series or not
print('Alia Bhatt' in movies.values) #checks whether the value is in the series or not

#looping
for i in movies:
    print(i) #Print the values
for i in movies.index:
    print(i) #Print the indexes

#Arithmetic Operators(Broadcasting) 1 Scalar gets broadcasted across the 1-D Array
print(100 - marks_series)

#Relational Operators
print(runs >= 50) #Returns a boolean series

#Boolean Indexing on Slices
    #Find the matches where kohli scored a 50 or a 100
print(runs[runs >= 50])
    #Find number of ducks
print(runs[runs == 0].size)
    #Find actors who have done more than 20 movies
m_temp = movies.value_counts()
print(m_temp)
#print(movies[movies.value_counts() > 20]) This will throw error because, the the indexes in the square brackets should be the movie names but it is actor names and thus pandas can't map it
print(m_temp[m_temp > 20])

#plotting graphs on series
subs_gained.plot()
plt.show()
subs_gained.plot(kind='bar')
plt.show()
m_temp = movies.value_counts()
m_temp[m_temp > 20].plot(kind='pie')
plt.show()
