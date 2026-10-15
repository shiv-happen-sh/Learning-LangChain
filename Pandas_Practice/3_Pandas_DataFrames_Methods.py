import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

movies = pd.read_csv(r'Pandas_Practice\movies.csv')
ipl = pd.read_csv(r'Pandas_Practice\ipl-matches.csv')

#value_counts (applicable on both series and DF)
a = pd.Series([1, 2, 2, 3, 4, 4, 5, 5, 5, 5])
print(a.value_counts())

marks = pd.DataFrame([
    [100, 80, 70],
    [90, 70, 7],
    [120, 100, 14],
    [80, 70, 14],
    [80, 70, 14]
], columns=['iq', 'marks', 'package'])
print(marks.value_counts())

#find which player has most player of the match in finals and semi finals, i.e. all the special matches
print(ipl[~ipl['MatchNumber'].str.isdigit()]['Player_of_Match'].value_counts())
#above one is the simplest way
#or print(ipl[ipl['MatchNumber'].isin(['Final', 'Qualifier 2', 'Qualifier 1', 'Eliminator', 'Qualifier', 'Elimination Final', '3rd Place Play-Off', 'Semi Final'])]['Player_of_Match'].value_counts())
#or print(ipl[(ipl['MatchNumber'] == 'Final') | (ipl['MatchNumber'] == 'Qualifier2') | (ipl['MatchNumber'] == 'Qualifier1') | (ipl['MatchNumber'] == 'Eliminator')... for every case basically]) for retrieving all the final and semi final matches basically special matches in ipl's case

#Toss Decision Plot
print(ipl['TossDecision'].value_counts().plot(kind='pie'))
plt.show()

#How many matches each team has played?
print((ipl['Team1'].value_counts() + ipl['Team2'].value_counts()).sort_values(ascending=False))

#sort_values (applicable to both series and DF)
x = pd.Series([12, 14, 1, 56, 89])
print(x.sort_values())
#using sort_values() on movies dataframe
print(movies.sort_values(['title_x']))
#applying sort_values() on nan
students = pd.DataFrame(
    {
        'name':['nitish','ankit','rupesh',np.nan,'mrityunjay',np.nan,'rishabh',np.nan,'aditya',np.nan],
        'college':['bit','iit','vit',np.nan,np.nan,'vlsi','ssit',np.nan,np.nan,'git'],
        'branch':['eee','it','cse',np.nan,'me','ce','civ','cse','bio',np.nan],
        'cgpa':[6.66,8.25,6.41,np.nan,5.6,9.0,7.4,10,7.4,np.nan],
        'package':[4,5,6,np.nan,6,7,8,9,np.nan,np.nan]
    }
)
print(students.sort_values('name')) #all nan values go to last
print(students.sort_values('name', na_position='first', ascending=False)) #bring nan values to the top and sorts in descending order
#inplace=True makes the changes in the actual dataframe

#sorting on multiple columns
print(movies.sort_values(['year_of_release', 'title_x'])) #order of sorting is year of release and then in that title_x
print(movies.sort_values(['year_of_release', 'title_x'], ascending=[True, False]))

#rank (applicable on series only not on DataFrames)
runs = pd.read_csv(r'Pandas_Practice\batsman_runs_ipl.csv')
print(runs['batsman_run'].rank(ascending=False)) #displays the rank of that particular player in this case 

#sort_index(applicable on both series and dataframes) and set_index(dataframes only)
#on series
mark = {
    'maths': 67,
    'english': 57,
    'science': 89,
    'hindi': 100
}
marks_series = pd.Series(mark)
print(marks_series.sort_index(ascending=False))
#on Dataframes
movies.set_index('title_x', inplace=True)
print(movies.sort_index(ascending=False))

#reset_index (applicable to both series and DataFrames both)
#on series
print(marks_series.reset_index()) #returns a DataFrame!!
#on DataFrames
movies.reset_index('title_x', inplace=True)
print(movies.sort_index(ascending=False))

#how to replace exisitng index without loosing the column
movies.reset_index().set_index('title_x')

#rename(dataframe only) 
print(movies.rename(columns={'imdb_id':'id', 'title_x':'link'})) #inplace=True for a permanent change
movies.set_index('title_x', inplace=True)
print(movies.rename(index={'Uri: The Surgical Strike': 'Uri'}))
#unique(applicable only on series)
temp = pd.Series([1, 1, 2, 2, 3, 3, 4, 4, 5, 5, np.nan, np.nan])
print(temp)
print(temp.unique())
print(ipl['Season'].unique())
#nunique(applicable on both series and DataFrames), nunique doesn't count nan
print(temp.nunique())
print(ipl.nunique())

#isnull and notnull(applicable to both series nd DataFrames)
data = {
    'name': ['nitish', 'ankit', 'rupesh', np.nan, 'mrityunjay', np.nan, 'rishabh', np.nan, 'aditya', np.nan],
    'college': ['bit', 'iit', 'vit', np.nan, np.nan, 'vlsi', 'ssit', np.nan, np.nan, 'git'],
    'branch': ['eee', 'it', 'cse', np.nan, 'me', 'ce', 'civ', 'cse', 'bio', np.nan],
    'cgpa': [6.66, 8.25, 6.41, np.nan, 5.60, 9.00, 7.40, 10.00, 7.40, np.nan],
    'package': [4.0, 5.0, 6.0, np.nan, 6.0, 7.0, 8.0, 9.0, np.nan, np.nan]
}
students = pd.DataFrame(data)
print(students.isnull())
print(students.notnull())
print(students['name'].isnull())#returns a boolean series
print(students['name'][students['name'].isnull()])
print(students['name'][students['name'].notnull()])
#hasnans(applicable only on series)
print(students['name'].hasnans)#return true if series has nan, else false

#dropna(applicable on both series and DataFrames)
print(students['name'].dropna())
print(students.dropna())#drops all the rows with atleast 1 nan value because of default parameter how='any'
print(students.dropna(how='all'))#drops all the rows with all values as nan
print(students.dropna(subset=['name', 'college']))#drops all the rows with nan value in name/college column

#fillna(applicable on both series and DataFrames)
print(students['name'].fillna('NA'))
#applying .hasnans on above statement will print false
print(students.fillna(0))
    #ffil (forward fill)
print(students['name'].ffill())
    #bfill (backward fill)
print(students['name'].bfill())

#drop_duplicates(applicable on both series and DataFrames)
#on series
print(pd.Series([1, 1, 2, 3, 2, 1 ,2 ,3, 1, 4]).drop_duplicates())
#on dataframe
print(marks.duplicated().sum())
print(marks.drop_duplicates())

#drop(applicable on both series and DataFrames)
#on series
print(pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).drop(index=[0, 6]))
#on DataFrames
print(students.drop(columns=['branch', 'cgpa']))#to delete the columns
print(students.drop(index=[0, 2])) #to drop rows, it alswo works with labeled index

#apply(applicable to both series and DataFrame)
#on series
def sigmoid(value):
    return 1 / 1 + np.exp(-value)
print(pd.Series([10, 20, 30, 40, 50]).apply(sigmoid))
#on DataFrame
data = {
    '1st point': [(3, 4), (-6, 5), (0, 0), (-10, 1), (4, 5)],
    '2nd point': [(-3, 4), (0, 0), (2, 2), (10, 10), (1, 1)]
}
df = pd.DataFrame(data)
def euclidean(row):
    pt_a = row['1st point']
    pt_b = row['2nd point']
    return ((pt_a[0] - pt_b[1])**2 + (pt_a[1] - pt_b[0])**2)**0.5
print(df.apply(euclidean, axis=1))#axis = 1 means we are applying the custom functions to rows and not columns

 