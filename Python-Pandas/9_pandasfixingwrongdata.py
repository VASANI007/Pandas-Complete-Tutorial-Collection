# wrong Data: its only a wrong data

# loading and reading the original dataframe
import pandas as pd
vd = pd.read_csv('dirtydata.csv')
print(vd.to_string())

# here we will set "Duration" = 45 in row 7:
import pandas as pd
vd = pd.read_csv('dirtydata.csv')
vd.loc[7,'Duration'] = 45
print(vd.to_string())

# for larger data set: now here we will loop through all the values in "Duration" column, if the value is higher than 120 than set it to 120.
import pandas as pd
vd = pd.read_csv('dirtydata.csv')
for i in vd.index:
    if vd.loc[i, "Duration"] > 120:
        vd.loc[i, "Duration"] = 120
print(vd.to_string())

# you can also remove the rows for wrong data in larger dataset.
import pandas as pd
vd = pd.read_csv('dirtydata.csv')
for i in vd.index:
    if vd.loc[i, "Duration"] > 120:
        vd.drop(i, inplace=True)
print(vd.to_string())