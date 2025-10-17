"""
APSO (Adaptive Particle Swarm Optimization) Feature Optimizer
Based on research paper implementation for WBAN feature optimization

Reference: "features are optimized with the APSO (adaptive particle swarm optimization)"

This module optimizes feature weights to improve ML model accuracy while
maintaining system functionality.
"""

import numpy as np
import pickle
from datetime import datetime

class APSOOptimizer:
    """
    Adaptive Particle Swarm Optimization for feature weight optimization
    
    Features being optimized: [temp, hr, spo2, motion, dummy, interference]
    
    Adaptive components:
    - Inertia weight (w): Decreases over iterations for convergence
    - Cognitive coefficient (c1): Particle's own experience
    - Social coefficient (c2): Swarm's collective knowledge
    """
    
    def __init__(self, n_features=5, n_particles=20, max_iterations=50):
        """
        Initialize APSO optimizer
        
        Args:
            n_features: Number of features to optimize weights for (default: 5)
            n_particles: Number of particles in swarm (default: 20)
            max_iterations: Maximum optimization iterations (default: 50)
        """
        self.n_features = n_features
        self.n_particles = n_particles
        self.max_iterations = max_iterations
        
        # Initialize feature weights (all equal initially)
        self.feature_weights = np.ones(n_features)
        
        # PSO parameters (adaptive)
        self.w_max = 0.9  # Maximum inertia weight
        self.w_min = 0.4  # Minimum inertia weight
        self.c1 = 2.0     # Cognitive coefficient
        self.c2 = 2.0     # Social coefficient
        
        # Particle swarm
        self.particles = None
        self.velocities = None
        self.personal_best_positions = None
        self.personal_best_scores = None
        self.global_best_position = None
        self.global_best_score = -np.inf
        
        # Optimization history
        self.optimization_history = []
        self.enabled = True  # Can be toggled on/off
        
        print("✅ APSO Feature Optimizer initialized")
        print(f"   Features: {n_features}, Particles: {n_particles}, Max iterations: {max_iterations}")
    
    def initialize_swarm(self):
        """Initialize particle positions and velocities"""
        # Particle positions: weights for each feature (0.1 to 2.0)
        self.particles = np.random.uniform(0.1, 2.0, (self.n_particles, self.n_features))
        
        # Velocities: small random values
        self.velocities = np.random.uniform(-0.1, 0.1, (self.n_particles, self.n_features))
        
        # Personal best positions (initially same as positions)
        self.personal_best_positions = self.particles.copy()
        self.personal_best_scores = np.full(self.n_particles, -np.inf)
        
        # Global best
        self.global_best_position = self.particles[0].copy()
        self.global_best_score = -np.inf
    
    def fitness_function(self, weights, X, y, model):
        """
        Evaluate fitness of feature weights
        
        Args:
            weights: Feature weights to evaluate
            X: Input features
            y: True labels
            model: ML model (SVM or ANFIS/RF)
            
        Returns:
            fitness_score: Higher is better (accuracy percentage)
        """
        # Apply weights to features
        X_weighted = X * weights
        
        # Predict using weighted features
        try:
            y_pred = model.predict(X_weighted)
            accuracy = np.mean(y_pred == y) * 100
            
            # Penalty for extreme weights (promote balanced weights)
            weight_penalty = np.std(weights) * 0.5
            
            fitness = accuracy - weight_penalty
            return fitness
        except Exception as e:
            # Return low fitness if prediction fails
            return 0.0
    
    def update_inertia_weight(self, iteration):
        """
        Adaptive inertia weight: decreases linearly over iterations
        Helps balance exploration (early) and exploitation (late)
        """
        w = self.w_max - (self.w_max - self.w_min) * (iteration / self.max_iterations)
        return w
    
    def optimize(self, X_train, y_train, model, verbose=True):
        """
        Run APSO optimization to find optimal feature weights
        
        Args:
            X_train: Training features
            y_train: Training labels
            model: Trained ML model
            verbose: Print optimization progress
            
        Returns:
            optimized_weights: Best feature weights found
        """
        if not self.enabled:
            if verbose:
                print("⚠️ APSO optimization is disabled, using default weights")
            return self.feature_weights
        
        if verbose:
            print("\n" + "="*70)
            print("🔄 APSO Feature Optimization Started")
            print("="*70)
        
        # Initialize swarm
        self.initialize_swarm()
        
        # Optimization loop
        for iteration in range(self.max_iterations):
            # Adaptive inertia weight
            w = self.update_inertia_weight(iteration)
            
            # Evaluate all particles
            for i in range(self.n_particles):
                # Calculate fitness
                fitness = self.fitness_function(
                    self.particles[i], X_train, y_train, model
                )
                
                # Update personal best
                if fitness > self.personal_best_scores[i]:
                    self.personal_best_scores[i] = fitness
                    self.personal_best_positions[i] = self.particles[i].copy()
                
                # Update global best
                if fitness > self.global_best_score:
                    self.global_best_score = fitness
                    self.global_best_position = self.particles[i].copy()
            
            # Update velocities and positions
            for i in range(self.n_particles):
                # Random factors
                r1 = np.random.random(self.n_features)
                r2 = np.random.random(self.n_features)
                
                # Velocity update (PSO equation)
                self.velocities[i] = (
                    w * self.velocities[i] +
                    self.c1 * r1 * (self.personal_best_positions[i] - self.particles[i]) +
                    self.c2 * r2 * (self.global_best_position - self.particles[i])
                )
                
                # Limit velocity (prevent explosion)
                self.velocities[i] = np.clip(self.velocities[i], -0.5, 0.5)
                
                # Position update
                self.particles[i] += self.velocities[i]
                
                # Boundary constraints (weights between 0.1 and 2.0)
                self.particles[i] = np.clip(self.particles[i], 0.1, 2.0)
            
            # Log progress
            if verbose and (iteration % 10 == 0 or iteration == self.max_iterations - 1):
                print(f"   Iteration {iteration+1}/{self.max_iterations}: "
                      f"Best Fitness = {self.global_best_score:.2f}%")
        
        # Update feature weights with best found
        self.feature_weights = self.global_best_position.copy()
        
        # Normalize weights to sum to number of features (maintain scale)
        self.feature_weights = (self.feature_weights / self.feature_weights.sum()) * self.n_features
        
        # Record optimization result
        self.optimization_history.append({
            'timestamp': datetime.now().isoformat(),
            'best_fitness': self.global_best_score,
            'weights': self.feature_weights.tolist(),
            'iterations': self.max_iterations
        })
        
        if verbose:
            print("="*70)
            print("✅ APSO Optimization Complete!")
            print(f"   Best Fitness: {self.global_best_score:.2f}%")
            print(f"   Optimized Weights: {self.feature_weights}")
            print("="*70 + "\n")
        
        return self.feature_weights
    
    def apply_weights(self, features):
        """
        Apply optimized weights to input features
        
        Args:
            features: Input features (numpy array or list)
            
        Returns:
            weighted_features: Features with APSO weights applied
        """
        if not self.enabled:
            return features
        
        features_array = np.array(features)
        
        # Handle single sample (reshape if needed)
        if features_array.ndim == 1:
            return features_array * self.feature_weights
        else:
            return features_array * self.feature_weights
    
    def toggle_optimization(self, enabled=True):
        """Enable or disable APSO optimization"""
        self.enabled = enabled
        status = "enabled" if enabled else "disabled"
        print(f"🔄 APSO optimization {status}")
        return self.enabled
    
    def get_weights(self):
        """Get current feature weights"""
        return self.feature_weights.tolist()
    
    def set_weights(self, weights):
        """Manually set feature weights"""
        if len(weights) != self.n_features:
            raise ValueError(f"Expected {self.n_features} weights, got {len(weights)}")
        self.feature_weights = np.array(weights)
        print(f"✅ Feature weights updated: {self.feature_weights}")
    
    def get_optimization_history(self):
        """Get optimization history"""
        return self.optimization_history
    
    def save_weights(self, filepath="apso_weights.pkl"):
        """Save optimized weights to file"""
        data = {
            'weights': self.feature_weights,
            'history': self.optimization_history,
            'enabled': self.enabled
        }
        with open(filepath, 'wb') as f:
            pickle.dump(data, f)
        print(f"✅ APSO weights saved to {filepath}")
    
    def load_weights(self, filepath="apso_weights.pkl"):
        """Load optimized weights from file"""
        try:
            with open(filepath, 'rb') as f:
                data = pickle.load(f)
            self.feature_weights = data['weights']
            self.optimization_history = data.get('history', [])
            self.enabled = data.get('enabled', True)
            print(f"✅ APSO weights loaded from {filepath}")
            print(f"   Weights: {self.feature_weights}")
            return True
        except FileNotFoundError:
            print(f"⚠️ No saved weights found at {filepath}")
            return False


# Standalone optimization script
if __name__ == "__main__":
    print("="*70)
    print("🧬 APSO Feature Optimization - Standalone Training")
    print("="*70)
    
    # Load SVM model
    try:
        with open("svm_model_real.pkl", "rb") as f:
            svm_model = pickle.load(f)
        print("✅ SVM model loaded")
    except FileNotFoundError:
        print("❌ SVM model not found. Run train_svm_real.py first.")
        exit(1)
    
    # Generate training data (same as SVM training)
    sensor_ranges = [
        {"name":"Chest","hr":(60,100),"temp":(36,37.5),"spo2":(95,100),"motion":(0,0.5)},
        {"name":"Wrist","hr":(55,90),"temp":(36,37),"spo2":(94,99),"motion":(0,1)},
        {"name":"Arm","hr":(50,90),"temp":(36,37),"spo2":(94,99),"motion":(0,1.5)},
        {"name":"Leg","hr":(50,85),"temp":(35.5,37),"spo2":(93,99),"motion":(0,2)},
        {"name":"Head","hr":(55,95),"temp":(36,37.5),"spo2":(95,100),"motion":(0,0.3)}
    ]
    
    X, y = [], []
    for node_id, r in enumerate(sensor_ranges):
        for j in range(300):
            temp = np.random.uniform(*r["temp"])
            hr = np.random.randint(*r["hr"])
            spo2 = np.random.uniform(*r["spo2"])
            motion = np.random.uniform(*r["motion"])
            dummy = np.random.random()
            
            if j < 150:
                interference = 0
            else:
                hr += np.random.randint(15,25)
                motion += np.random.uniform(0.5,1.5)
                spo2 -= np.random.uniform(5,10)
                interference = 1
            
            X.append([temp, hr, spo2, motion, dummy])
            y.append(interference)
    
    X = np.array(X)
    y = np.array(y)
    
    print(f"📊 Dataset: {len(X)} samples, {X.shape[1]} features")
    
    # Initialize APSO
    apso = APSOOptimizer(n_features=5, n_particles=20, max_iterations=50)
    
    # Optimize weights
    optimized_weights = apso.optimize(X, y, svm_model, verbose=True)
    
    # Test performance with and without optimization
    print("\n📊 Performance Comparison:")
    
    # Without optimization
    y_pred_default = svm_model.predict(X)
    acc_default = np.mean(y_pred_default == y) * 100
    print(f"   Default weights: {acc_default:.2f}% accuracy")
    
    # With optimization
    X_weighted = apso.apply_weights(X)
    y_pred_optimized = svm_model.predict(X_weighted)
    acc_optimized = np.mean(y_pred_optimized == y) * 100
    print(f"   APSO weights:    {acc_optimized:.2f}% accuracy")
    print(f"   Improvement:     {acc_optimized - acc_default:+.2f}%")
    
    # Save weights
    apso.save_weights("apso_weights.pkl")
    
    print("\n" + "="*70)
    print("✅ APSO optimization complete and weights saved!")
    print("="*70)
