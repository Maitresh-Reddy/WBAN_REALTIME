import pickle, numpy as np
with open("svm_model_real.pkl","rb") as f: svm_model = pickle.load(f)
with open("node_classifier.pkl","rb") as f: node_model = pickle.load(f)

def classify_interference(data):
    features = np.array(data["features"]).reshape(1,-1)
    interference_flag = int(svm_model.predict(features)[0])
    prob = svm_model.predict_proba(features)[0][1]
    if interference_flag==1: interference_type = "High RF" if prob>0.75 else "Low RF"
    else: interference_type="None"
    node_features = np.array(data["features"] + [interference_flag]).reshape(1,-1)
    node_trust_flag = int(node_model.predict(node_features)[0])
    node_trust = "Malicious" if node_trust_flag==1 else "Trusted"
    return interference_flag, interference_type, node_trust
