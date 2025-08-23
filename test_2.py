# from collections import Counter

nums = [1,2,3,4,1,2,5,4,8,1,2,4,5,1,2,3,5]


# data = Counter(nums)
# print(data)
    
import pandas as pd 

data = pd.Series(nums)
print(data.value_counts())