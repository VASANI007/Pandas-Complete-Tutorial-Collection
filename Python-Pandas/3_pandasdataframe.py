# Dataframe: it is a 2D data structure like a 2D array with table incl. rows and columns.
import pandas as pd
data = {"cal": [420, 380, 390], "dur":[50, 40, 45]}
vd = pd.DataFrame(data)
print(vd)

# Locate row: pandas use the loc attibute to return one or more specified row.

import pandas as pd
data = {"cal": [420, 380, 390], "dur":[50, 40, 45]}
vd = pd.DataFrame(data)
print(vd.loc[0])

# example of returning row 0 and 1
import pandas as pd
data = {"cal": [420, 380, 390], "dur":[50, 40, 45]}
vd = pd.DataFrame(data)
print(vd.loc[[0,1]])

# named Index: with the index arg, you can name your own index.
import pandas as pd
data = {"cal": [420, 380, 390], "dur":[50, 40, 45]}
vd = pd.DataFrame(data, index=["day1", "day2", "day3"])
print(vd)

# locate the named index:
import pandas as pd
data = {"cal": [420, 380, 390], "dur":[50, 40, 45]}
vd = pd.DataFrame(data, index=["day1", "day2", "day3"])
print(vd.loc["day2"])

# output in a dataframe:
import pandas as pd
data = {"cal": [420, 380, 390], "dur":[50, 40, 45]}
vd = pd.DataFrame(data, index=["day1", "day2", "day3"])
print(vd.loc[["day1", "day2","day3"]])

# load the data from the csv file into dataframe i.e data.csv
import pandas as pd
fileload = pd.read_csv('data.csv')
print(fileload)
