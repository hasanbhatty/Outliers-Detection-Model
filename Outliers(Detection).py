import pandas as pd 

data = {'Age': [18, 19, 20, 21, 22, 95]}

df = pd.DataFrame(data)

Q1 = df['Age'].quantile(0.25)
Q3 = df['Age'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df_no_outliers = df[(df['Age'] >= lower_bound) & (df['Age'] <= upper_bound)]

print("Original Data:\n", df)
print("\nwithout Outliers:\n", df_no_outliers)