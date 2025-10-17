import numpy as np
from sklearn.svm import SVC
import pickle
from sklearn.utils import shuffle

# Node sensor ranges
sensor_ranges = [
    {"name":"Chest","hr":(60,100),"temp":(36,37.5),"spo2":(95,100),"motion":(0,0.5)},
    {"name":"Wrist","hr":(55,90),"temp":(36,37),"spo2":(94,99),"motion":(0,1)},
    {"name":"Arm","hr":(50,90),"temp":(36,37),"spo2":(94,99),"motion":(0,1.5)},
    {"name":"Leg","hr":(50,85),"temp":(35.5,37),"spo2":(93,99),"motion":(0,2)},
    {"name":"Head","hr":(55,95),"temp":(36,37.5),"spo2":(95,100),"motion":(0,0.3)}
]

X, y = [], []

# Generate data
for node_id, r in enumerate(sensor_ranges):
    for j in range(300):  # 300 samples per node
        temp = np.random.uniform(*r["temp"])
        hr = np.random.randint(*r["hr"])
        spo2 = np.random.uniform(*r["spo2"])
        motion = np.random.uniform(*r["motion"])
        dummy = np.random.random()

        # Force roughly 50/50 split of Safe (0) and Interference (1)
        if j < 150:
            interference = 0
        else:
            # Generate interference cases by exceeding normal limits
            hr += np.random.randint(15,25)
            motion += np.random.uniform(0.5,1.5)
            spo2 -= np.random.uniform(5,10)
            interference = 1

        X.append([temp, hr, spo2, motion, dummy])
        y.append(interference)

# Shuffle data
X, y = shuffle(np.array(X), np.array(y), random_state=42)

print("Classes in dataset:", np.unique(y))

# Train SVM
model = SVC(kernel='rbf', probability=True, random_state=42)
model.fit(X, y)

# Save model
with open("svm_model_real.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ SVM trained successfully with both Safe and Interference classes")
