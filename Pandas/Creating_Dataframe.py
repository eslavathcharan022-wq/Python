import pandas as pd

data = {
    'Name': ['charan','teja','dinesh','krishna','sai'],
    'Age' : [18,18,19,20,19],
    'Phone No' : [9966590447,8555948391,7387477372,8379362372,7289242810],
    'Address' : ['TKR','LB Nagar','Chintal','Lingampally','KPHB']
}
frds_df = pd.DataFrame(data)
print(frds_df.head(2))