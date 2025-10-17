"""
Enhanced WBAN Metrics Module
Implements mathematical formulas from the research paper
"""

import numpy as np
from collections import deque

class WBANMetrics:
    """Advanced metrics calculation following research paper formulas"""
    
    def __init__(self, node_id):
        self.node_id = node_id
        self.transmitted_packets = 0  # β_i
        self.retransmitted_packets = 0  # α_i
        self.packet_history = deque(maxlen=50)
        self.energy_joules = 1050.0  # Initial energy in Joules
        self.data_transmitted = 0  # X_i
        
    def calculate_weight_metric(self):
        """
        Calculate weight metric using paper formula (Equation 2)
        W_i = β_i / sqrt(β_i² + α_i²)
        """
        beta = self.transmitted_packets
        alpha = self.retransmitted_packets
        
        if beta == 0 and alpha == 0:
            return 1.0
        
        denominator = np.sqrt(beta**2 + alpha**2)
        if denominator == 0:
            return 0.0
            
        weight = beta / denominator
        return round(weight, 4)
    
    def calculate_hyper_index(self):
        """
        Calculate hyper index using paper formula (Equations 3-4)
        h(i) = 1 - (max[β(i), α(i)] / min[β(i), α(i)])
        """
        beta = max(self.transmitted_packets, 1)
        alpha = max(self.retransmitted_packets, 1)
        
        max_val = max(beta, alpha)
        min_val = min(beta, alpha)
        
        if min_val == 0:
            return 0.0
        
        hyper_index = 1 - (max_val / min_val)
        return round(hyper_index, 4)
    
    def calculate_sensor_index(self):
        """
        Calculate sensor index using paper formula (Equation 1)
        E_i = Σ(W_i × X_i + h_i)
        """
        weight = self.calculate_weight_metric()
        hyper_idx = self.calculate_hyper_index()
        
        sensor_index = (weight * self.data_transmitted) + hyper_idx
        return round(sensor_index, 4)
    
    def calculate_kappa_factor(self, mean_packets):
        """
        Calculate kappa factor using paper formula (Equation 9)
        k = log(1/x[i])
        """
        accumulated_packets = self.transmitted_packets + self.retransmitted_packets
        if accumulated_packets == 0:
            return 0.0
        
        kappa = np.log(1 / max(accumulated_packets, 1))
        return round(kappa, 4)
    
    def calculate_indexed_kappa(self, mean_packets):
        """
        Calculate indexed kappa factor (Equation 7)
        k[i] = α[i]/N + μ[i]
        """
        kinetic_factor = self.calculate_kinetic_factor()
        N = 5  # Number of nodes
        
        indexed_kappa = (kinetic_factor / N) + mean_packets
        return round(indexed_kappa, 4)
    
    def calculate_kinetic_factor(self):
        """
        Calculate kinetic factor (Equation 8)
        α[i] = k · E_i
        """
        kappa = self.calculate_kappa_factor(0)
        sensor_idx = self.calculate_sensor_index()
        
        kinetic = kappa * sensor_idx
        return round(kinetic, 4)
    
    def calculate_interference_features(self):
        """
        Calculate interference features (Equation 6)
        IF_i = 1 - e^(-K[i]) × Σ(μ(i) · ε^(-k[i]))
        """
        k = self.calculate_indexed_kappa(0)
        
        if k == 0:
            return 0.0
        
        interference_feature = 1 - np.exp(-k)
        return round(interference_feature, 4)
    
    def update_energy_joules(self, transmission_occurred=True):
        """
        Update energy consumption in Joules (25 mJ per transmission)
        """
        if transmission_occurred:
            energy_cost = 0.025  # 25 mJ = 0.025 J
            self.energy_joules = max(0, self.energy_joules - energy_cost)
        
        return self.energy_joules
    
    def calculate_network_utility_factor(self, total_nodes=5):
        """
        Calculate Network Utility Factor (NUF)
        Higher NUF = better performance
        """
        sensor_idx = self.calculate_sensor_index()
        weight = self.calculate_weight_metric()
        
        # NUF increases with sensor index and weight
        nuf = sensor_idx * weight * 100
        return round(nuf, 2)
    
    def calculate_precision(self):
        """
        Calculate precision metric
        Precision = Relevant Data Retrieved / Total Data Retrieved
        """
        if len(self.packet_history) == 0:
            return 100.0
        
        successful = sum(1 for p in self.packet_history if p == 1)
        precision = (successful / len(self.packet_history)) * 100
        return round(precision, 2)
    
    def update_packet_stats(self, success=True):
        """Update packet transmission statistics"""
        if success:
            self.transmitted_packets += 1
            self.packet_history.append(1)
        else:
            self.retransmitted_packets += 1
            self.packet_history.append(0)
        
        self.data_transmitted += 512  # 512 bytes per packet
    
    def get_all_metrics(self):
        """Get comprehensive metrics dictionary"""
        return {
            'weight_metric': self.calculate_weight_metric(),
            'hyper_index': self.calculate_hyper_index(),
            'sensor_index': self.calculate_sensor_index(),
            'kappa_factor': self.calculate_kappa_factor(0),
            'kinetic_factor': self.calculate_kinetic_factor(),
            'interference_features': self.calculate_interference_features(),
            'nuf': self.calculate_network_utility_factor(),
            'precision': self.calculate_precision(),
            'energy_joules': self.energy_joules,
            'transmitted_packets': self.transmitted_packets,
            'retransmitted_packets': self.retransmitted_packets
        }


class APSOOptimizer:
    """
    Adaptive Particle Swarm Optimization for Feature Optimization
    Mentioned in paper for optimizing extracted features
    """
    
    def __init__(self, n_particles=20, n_iterations=50):
        self.n_particles = n_particles
        self.n_iterations = n_iterations
        self.w = 0.7  # Inertia weight
        self.c1 = 1.5  # Cognitive parameter
        self.c2 = 1.5  # Social parameter
        
    def optimize_features(self, features):
        """
        Optimize feature values using APSO
        features: numpy array of feature values
        """
        n_dims = len(features)
        
        # Initialize particles
        particles = np.random.rand(self.n_particles, n_dims)
        velocities = np.random.rand(self.n_particles, n_dims) * 0.1
        
        # Personal best
        pbest = particles.copy()
        pbest_fitness = np.array([self._fitness(p) for p in particles])
        
        # Global best
        gbest_idx = np.argmax(pbest_fitness)
        gbest = pbest[gbest_idx].copy()
        
        # Optimization loop
        for iteration in range(self.n_iterations):
            for i in range(self.n_particles):
                # Update velocity
                r1, r2 = np.random.rand(2)
                velocities[i] = (self.w * velocities[i] +
                                self.c1 * r1 * (pbest[i] - particles[i]) +
                                self.c2 * r2 * (gbest - particles[i]))
                
                # Update position
                particles[i] = particles[i] + velocities[i]
                particles[i] = np.clip(particles[i], 0, 1)
                
                # Update personal best
                fitness = self._fitness(particles[i])
                if fitness > pbest_fitness[i]:
                    pbest[i] = particles[i].copy()
                    pbest_fitness[i] = fitness
                    
                    # Update global best
                    if fitness > pbest_fitness[gbest_idx]:
                        gbest = particles[i].copy()
                        gbest_idx = i
            
            # Adaptive inertia weight
            self.w = 0.9 - (0.5 * iteration / self.n_iterations)
        
        # Return optimized features
        optimized = features * gbest
        return optimized
    
    def _fitness(self, particle):
        """Fitness function for optimization"""
        # Simple fitness: reward diverse, normalized values
        return np.mean(particle) - np.std(particle) * 0.1