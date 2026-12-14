import pandas as pd

Basic_data = {
    'Name': ['charan','teja','dinesh','krishna','sai'],
    'Age' : [18,18,19,20,19],
    'Address' : ['TKR','LB Nagar','Chintal','Lingampally','KPHB'],
    'Blood Group' : ['O+','B+','AB-','B-','O-']
}

basic_df = pd.DataFrame(Basic_data)

Contact_data = {
    'Name': ['charan','teja','dinesh','krishna','sai'],
    'Phone No' : [9966590447,8555948391,7387477372,8379362372,7289242810],
    'Email' : ['charan@gmail.com','teja@gmail.com','dinesh@gmail.com','krishna@gmail.com','sai@gmail.com']
}

contact_df = pd.DataFrame(Contact_data)

merged_df = pd.merge(basic_df,contact_df,on='Name')

print("Basic Data:\n",basic_df)
print('\n\n')

print("Contact Details:\n",contact_df)
print('\n\n')

print("Merged DataFrame:\n",merged_df)