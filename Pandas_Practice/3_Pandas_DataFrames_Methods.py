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
