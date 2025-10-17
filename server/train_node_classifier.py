import numpy as np
from sklearn.ensemble import RandomForestClassifier
import pickle
from sklearn.utils import shuffle

nodes = [
    {"hr":(60,100),"temp":(36,37.5),"spo2":(95,100),"motion":(0,0.5)},
    {"hr":(55,90),"temp":(36,37),"spo2":(94,99),"motion":(0,1)},
    {"hr":(50,90),"temp":(36,37),"spo2":(94,99),"motion":(0,1.5)},
    {"hr":(50,85),"temp":(35.5,37),"spo2":(93,99),"motion":(0,2)},
    {"hr":(55,95),"temp":(36,37.5),"spo2":(95,100),"motion":(0,0.3)}
]

X, y = [], []

for node_id, r in enumerate(nodes):
    for _ in range(300):
        temp = np.random.uniform(*r["temp"])
        hr = np.random.randint(*r["hr"])
        spo2 = np.random.uniform(*r["spo2"])
        motion = np.random.uniform(*r["motion"])
        dummy = np.random.random()
        interference = 1 if (hr>r["hr"][1]+10 or spo2<90 or motion>r["motion"][1]+0.5) else 0
        label = 1 if interference==1 and (hr>r["hr"][1] or motion>r["motion"][1]) else 0
        X.append([temp, hr, spo2, motion, dummy, interference])
        y.append(label)

X, y = shuffle(np.array(X), np.array(y), random_state=42)
print("Classes:", np.unique(y))

model = RandomForestClassifier(n_estimators=150)
model.fit(X, y)
with open("node_classifier.pkl","wb") as f: pickle.dump(model,f)
print("✅ Node classifier trained")
