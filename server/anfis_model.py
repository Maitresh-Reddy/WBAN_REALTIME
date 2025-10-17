"""
ANFIS (Adaptive Neuro-Fuzzy Inference System) Model
Shared module for training and inference
"""

import numpy as np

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