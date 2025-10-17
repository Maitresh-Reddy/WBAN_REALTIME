"""
ANFIS (Adaptive Neuro-Fuzzy Inference System) Implementation
for Node Classification in WBAN
This provides a more advanced alternative to Random Forest
"""

import numpy as np
import pickle
from sklearn.utils import shuffle
from sklearn.model_selection import train_test_split

class SimpleANFIS:
    """
    Simplified ANFIS implementation for node trust classification
    Uses fuzzy membership functions and neural network learning
    """
    def __init__(self, n_features=6, n_rules=9):
        self.n_features = n_features
        self.n_rules = n_rules
        
        # Initialize fuzzy membership parameters (Gaussian)
        # Each rule has mean and std for each feature
        self.means = np.random.randn(n_rules, n_features)
        self.stds = np.ones((n_rules, n_features)) * 0.5
        
        # Consequent parameters (linear combination)
        self.consequents = np.random.randn(n_rules, n_features + 1) * 0.1
        
    def gaussian_mf(self, x, mean, std):
        """Gaussian membership function"""
        return np.exp(-0.5 * ((x - mean) / std) ** 2)
    
    def forward(self, X):
        """Forward pass through ANFIS"""
        batch_size = X.shape[0]
        
        # Layer 1: Calculate firing strengths for each rule
        firing_strengths = np.ones((batch_size, self.n_rules))
        for i in range(self.n_rules):
            for j in range(self.n_features):
                mf_values = self.gaussian_mf(X[:, j], self.means[i, j], self.stds[i, j])
                firing_strengths[:, i] *= mf_values
        
        # Layer 2: Normalize firing strengths
        firing_sum = firing_strengths.sum(axis=1, keepdims=True) + 1e-10
        normalized_strengths = firing_strengths / firing_sum
        
        # Layer 3: Calculate consequents
        X_extended = np.column_stack([X, np.ones(batch_size)])
        outputs = np.zeros(batch_size)
        
        for i in range(self.n_rules):
            rule_output = np.dot(X_extended, self.consequents[i])
            outputs += normalized_strengths[:, i] * rule_output
        
        return outputs
    
    def predict(self, X):
        """Predict class (0: Trusted, 1: Malicious)"""
        outputs = self.forward(X)
        return (outputs > 0.5).astype(int)
    
    def predict_proba(self, X):
        """Predict probability"""
        outputs = self.forward(X)
        # Sigmoid activation
        probs = 1 / (1 + np.exp(-outputs))
        return np.column_stack([1 - probs, probs])
    
    def fit(self, X, y, epochs=100, lr=0.01):
        """
        Train ANFIS using gradient descent
        Simplified training (full ANFIS uses hybrid learning)
        """
        print(f"Training ANFIS with {self.n_rules} rules...")
        
        for epoch in range(epochs):
            # Forward pass
            outputs = self.forward(X)
            
            # Calculate loss (MSE)
            loss = np.mean((outputs - y) ** 2)
            
            # Backward pass (simplified gradient descent)
            error = outputs - y
            
            # Update consequent parameters
            for i in range(self.n_rules):
                grad = np.mean(error.reshape(-1, 1) * np.column_stack([X, np.ones(len(X))]), axis=0)
                self.consequents[i] -= lr * grad
            
            if (epoch + 1) % 20 == 0:
                accuracy = np.mean((outputs > 0.5).astype(int) == y) * 100
                print(f"Epoch {epoch+1}/{epochs} - Loss: {loss:.4f} - Accuracy: {accuracy:.2f}%")
        
        return self

# Generate training data for WBAN node classification
def generate_wban_data():
    """Generate realistic WBAN sensor data with labels"""
    nodes = [
        {"hr":(60,100),"temp":(36,37.5),"spo2":(95,100),"motion":(0,0.5)},
        {"hr":(55,90),"temp":(36,37),"spo2":(94,99),"motion":(0,1)},
        {"hr":(50,90),"temp":(36,37),"spo2":(94,99),"motion":(0,1.5)},
        {"hr":(50,85),"temp":(35.5,37),"spo2":(93,99),"motion":(0,2)},
        {"hr":(55,95),"temp":(36,37.5),"spo2":(95,100),"motion":(0,0.3)}
    ]

    X, y = [], []

    for node_id, r in enumerate(nodes):
        for j in range(300):
            temp = np.random.uniform(*r["temp"])
            hr = np.random.randint(*r["hr"])
            spo2 = np.random.uniform(*r["spo2"])
            motion = np.random.uniform(*r["motion"])
            dummy = np.random.random()

            # Generate malicious behavior
            if j < 200:  # 200 trusted samples
                interference = 0 if j < 150 else 1
                label = 0  # Trusted
            else:  # 100 malicious samples
                hr += np.random.randint(20,35)
                motion += np.random.uniform(1.0,2.5)
                spo2 -= np.random.uniform(8,15)
                interference = 1
                label = 1  # Malicious

            X.append([temp, hr, spo2, motion, dummy, interference])
            y.append(label)

    X, y = shuffle(np.array(X), np.array(y), random_state=42)
    return X, y

# Train and save ANFIS model
if __name__ == "__main__":
    print("="*60)
    print("🧠 ANFIS-Based Node Classifier for WBAN")
    print("="*60)
    
    # Generate data
    X, y = generate_wban_data()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"\n📊 Dataset Statistics:")
    print(f"   Training samples: {len(X_train)}")
    print(f"   Test samples: {len(X_test)}")
    print(f"   Trusted nodes: {np.sum(y == 0)}")
    print(f"   Malicious nodes: {np.sum(y == 1)}")
    
    # Normalize features
    X_mean = X_train.mean(axis=0)
    X_std = X_train.std(axis=0) + 1e-10
    X_train_norm = (X_train - X_mean) / X_std
    X_test_norm = (X_test - X_mean) / X_std
    
    # Train ANFIS
    print(f"\n🚀 Training ANFIS model...")
    anfis = SimpleANFIS(n_features=6, n_rules=9)
    anfis.fit(X_train_norm, y_train, epochs=100, lr=0.01)
    
    # Evaluate
    y_pred = anfis.predict(X_test_norm)
    accuracy = np.mean(y_pred == y_test) * 100
    
    # Calculate metrics
    true_pos = np.sum((y_pred == 1) & (y_test == 1))
    false_pos = np.sum((y_pred == 1) & (y_test == 0))
    true_neg = np.sum((y_pred == 0) & (y_test == 0))
    false_neg = np.sum((y_pred == 0) & (y_test == 1))
    
    precision = true_pos / (true_pos + false_pos) if (true_pos + false_pos) > 0 else 0
    recall = true_pos / (true_pos + false_neg) if (true_pos + false_neg) > 0 else 0
    f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    
    print(f"\n✅ Training Complete!")
    print(f"="*60)
    print(f"📈 Performance Metrics:")
    print(f"   Test Accuracy: {accuracy:.2f}%")
    print(f"   Precision: {precision:.2f}")
    print(f"   Recall: {recall:.2f}")
    print(f"   F1-Score: {f1_score:.2f}")
    print(f"   True Positives: {true_pos}")
    print(f"   False Positives: {false_pos}")
    print(f"   True Negatives: {true_neg}")
    print(f"   False Negatives: {false_neg}")
    
    # Save model
    model_data = {
        'anfis': anfis,
        'X_mean': X_mean,
        'X_std': X_std
    }
    
    with open("anfis_node_classifier.pkl", "wb") as f:
        pickle.dump(model_data, f)
    
    print(f"\n💾 Model saved as 'anfis_node_classifier.pkl'")
    print(f"="*60)
    
    # Test inference
    print(f"\n🧪 Testing inference on sample data:")
    sample = X_test_norm[:5]
    predictions = anfis.predict(sample)
    probabilities = anfis.predict_proba(sample)
    
    for i, (pred, prob) in enumerate(zip(predictions, probabilities)):
        status = "MALICIOUS" if pred == 1 else "TRUSTED"
        confidence = prob[pred] * 100
        print(f"   Sample {i+1}: {status} (Confidence: {confidence:.1f}%)")
    
    print(f"\n✅ ANFIS classifier ready for deployment!")
    print(f"   Use this model for more accurate malicious node detection.")
    print(f"="*60)