from sklearn.preprocessing  import LabelEncoder
import pandas as pd
le = LabelEncoder()
df = pd.read_csv("data.csv")
df_label = df.copy()
#-----------------label Encoding----------------------------
df_label["Gender_Encoded"] = le.fit_transform(df_label["Gender"])
df_label["Passed_Encoded"] = le.fit_transform(df_label["Passed"])
print("\nLabel Encoded Data")
print(df_label[["Name","Gender","Gender_Encoded","Passed","Passed_Encoded"]])
#------------------One-Hot Encoding-------------------------
df_encoded = pd.get_dummies(df_label,columns =["City"])
print("\nOne Hot Encoded Data")
print(df_encoded)
