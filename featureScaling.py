# from sklearn.preprocessing import StandardScaler, MinMaxScaler
# Scaler = StandardScaler()
# X_scaled = Scaler.fit_transform()
# Scaler = MinMaxScaler()
# X_scaled = Scaler.fit_transform()

import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.model_selection import train_test_split
data = {
    "StudyHours": [1,2,3,4,5],
    "TestScore":[40,50,60,70,80]
}
df = pd.DataFrame(data)

#-----------Standard Scaler--------
Standard_Scaler = StandardScaler()
Standard_Scaled = Standard_Scaler.fit_transform(df)
print("\nStandard Scaled Data")
print(pd.DataFrame(Standard_Scaled, columns= ["StudyHours","TestScore"]))

