import pandas as pd
#Create a data frame
df = pd.DataFrame({
    'Name' : ['Aarin', 'Alex'], 
    'Age' : [14, 15],
    'City' : ['Copenhagen', 'Hundige']
})
print(df.head(),'\n')#head() gives us the first five rows if dataframe.

print(df.shape,'\n')
print(df['Name'],'\n')

#Retreive the maxium value of 'Age' column
print(df['Age'].max(),'\n')
print(type(df['Age']),'\n')

#How many columns and rows in Age
print(df['Age'].shape,'\n')

#Gives the typical summary of the data
print(df.info(),'\n')
