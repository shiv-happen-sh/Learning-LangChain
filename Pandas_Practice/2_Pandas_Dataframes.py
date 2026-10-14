import pandas as pd
import numpy as np

#Dataframe is basically a 2-D Structure of data, basically a table, where every row or column of the table is called a series

#Creating DataFrames

    #using lists
student_data = [
    [100, 80, 10],
    [90, 70, 7],
    [120, 100, 14],
    [80, 50, 2]
]
Student = pd.DataFrame(student_data, columns=['iq', 'marks', 'package'])
print(Student)
    #using dictionary
student_dict = {
    'iq': [100, 90, 120, 80],
    'marks': [80, 70, 100, 50],
    'package': [10, 7, 14, 2]
}
print(pd.DataFrame(student_dict))
    #using read_csv
movies = pd.read_csv(r'Pandas_Practice\movies.csv')
ipl = pd.read_csv(r'Pandas_Practice\ipl-matches.csv')

#DataFrames Attributes and Methods
    #shape
print(movies.shape)
    #dtype
print(movies.dtypes)
    #index
print(movies.index)
    #columns
print(movies.columns)
    #values
print(movies.values)
    #head and tail
print(movies.head(3))
print(movies.tail(2))
    #sample
print(movies.sample(2))
    #info
print(movies.info())
    #describe
print(movies.describe())
    #isnull
print(movies.isnull())
print(movies.isnull().sum())
    #duplicated
print(movies.duplicated())
print(movies.duplicated().sum())
    #rename
Student.rename(columns={'marks': 'percent', 'package': 'lpa'}, inplace=True)
#inplace = True allows to do permanent changes in the DataFrame
print(Student) 
 
#Mathematical Methods
    #sum
print(Student.sum()) #col-wise sum
print(Student.sum(axis=1)) #row-wise sum
    #mean
print(Student.mean(axis=1)) #row-wise mean
print(Student.mean(axis=0)) #col-wise mean
    #Likely we have median, mode and variance

#Selecting columns from a DataFrame
print(movies['title_x'])
print(type(movies['title_x'])) #Its a Series, basically DF is made up of multiple Series
print(ipl['Venue'])

#Selecting multiple columns from a DataFrame
print(movies[['title_x', 'year_of_release', 'actors']]) #it also prints in the same order
print(ipl[['Team1', 'Team2', 'WinningTeam']])

#Selecting rows from a DataFrame
    #iloc(seaching using index positions) and loc(searching using index labels)
student_dict = {
    'name': ['A', 'B', 'C', 'D', 'E', 'F'],
    'iq': [100, 90, 120, 80, 0, 0],
    'marks': [80, 70, 100, 50, 0, 0],
    'package': [10, 7, 14, 2, 0, 0]
}
students = pd.DataFrame(student_dict)
students.set_index('name', inplace=True)
print(students)
    #single row
print(movies.iloc[0]) #returns a series as only a single column
    #multiple rows
print(movies.iloc[0:5]) #returns a DF
print(movies[5:16:2])
print(movies.iloc[[0, 4, 5]]) #Fancy indexing also works

    #loc
    #single row
print(students.loc['A']) #returns a series using our specified index
print(students.loc['A':'D']) #loc includes the second position as well unlike iloc, python and others

#Selecting both rows and columns
print(movies.iloc[0:3, 0:4]) #represents 3 rows and 4 cols
print(movies.loc[0:3, 'title_x':'poster_path'])
#TO REMEMBER: ILOC -> Specifiy Index postitions
#             LOC  -> Specify Specified Index i.e. whatever you set the index to

#Filtering a DataFrame (ONE OF THE MOST IMP THINGS)
    #Find all the ipl winners
print((ipl[ipl['MatchNumber'] == 'Final'])[['WinningTeam', 'Season']])
#Basically if ipl matchnumber is final, then mask it to ipl dataframe to get final matches and then extract the winningteam and season column out of them
    #How many super over finished have occurred
print(ipl[ipl['SuperOver'] == 'Y'].count()['ID'])
    #How many matches has csk won in kolkata
print(ipl[(ipl['WinningTeam'] == 'Chennai Super Kings') & (ipl['City'] == 'Kolkata')][['WinningTeam', 'City', 'MatchNumber', 'Date']])
    #Toss winner is match winner in percentage
print(ipl[ipl['TossWinner'] == ipl['WinningTeam']][['TossWinner', 'WinningTeam']].shape[0] * 100 / ipl.shape[0])
    #Action movies with rating higher than 7.5
print(movies[(movies['genres'].str.split('|').apply(lambda x: 'Action' in x)) & (movies['imdb_rating'] > 7.5)])
#apply is a pandas method that runs a custom function on every single element in a series, here the series is x as genres column is now a list of words

#Adding new Columns
movies['Country'] = 'India'
print(movies)

#Adding new columns from exisitng columns

movies['Lead'] = movies['actors'].str.split('|').str[0]
#movies['Lead'] = movies['actors].str.split('|').apply(lambda x: x[0]) does not work, because some o the actors values are null which pandas treats as floats, thus python tries to access float_value[0], which throws an error, using str removes that issue
#dropna method can also be used 
#dropna removes all the rows with any column having missing values if desired column is not mentioned using the keyword subset
#movies['Lead'] = movies.dropna(subset=['actors'])['actors'].str.split('|').apply(lambda x: x[0])
#using subset = 'actors' only removes the rows where the 'actors' column has a missing value
print(movies)

#Important DataFrame Functions
    #astype
print(ipl.info())
ipl['ID'] = ipl['ID'].astype('int32')
print(ipl.info())

ipl['Season'] = ipl['Season'].astype('category')
print(ipl.info())