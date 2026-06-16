
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

rows=[]
for t in range(40,101,5):
    vib=max(1,(t-30)/10)
    pres=max(20,(t-20)/2)
    if t<60: status=0
    elif t<80: status=1
    else: status=2
    rows.append([t,vib,pres,status])

df=pd.DataFrame(rows,columns=["temperature","vibration","pressure","status"])
X=df[["temperature","vibration","pressure"]]
y=df["status"]

model=RandomForestClassifier(n_estimators=200,random_state=42)
model.fit(X,y)
joblib.dump(model,"model.pkl")
print("model saved")
