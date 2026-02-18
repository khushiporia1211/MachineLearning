from sklearn.linear_model import LogisticRegression
X = [[1],[2],[3],[4],[5]]
y =[0,0,1,1,1]
model = LogisticRegression()
model.fit(X,y)
hours = float(input("Enter number of studied hours: "))
result = model.predict([[hours]])[0]

if result==1:
    print(f"Based on your studied hours {hours} you are likely to PASS")
else:
    print(f"Based on your studied hours {hours} you are likely to FAIL")
