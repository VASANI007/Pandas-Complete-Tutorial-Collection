# removing the duplicate values: 1st you need to discover the duplicate values via duplicated() method.

# loading and reading the original dataframe
import pandas as pd
vd = pd.read_csv('dirtydata.csv')
print(vd.to_string())

# returns True for every row that is duplicate otherwise return false:
import pandas as pd
vd = pd.read_csv('dirtydata.csv')
print(vd.duplicated())

# removing the duplicate from the data set. via drop_duplicates()
import pandas as pd
vd = pd.read_csv('dirtydata.csv')
vd.drop_duplicates(inplace=True)
print(vd.to_string())
