"""
Test script to verify routing efficiency and health calculations
"""
import numpy as np

class AdaptiveRouter:
    def __init__(self, num_nodes=5):
        self.num_nodes = num_nodes
        self.node_health_scores = {f"node_{i}": 100.0 for i in range(num_nodes)}
        self.routing_table = {}
        self.route_changes = 0
        self.total_updates = 0

    def update_node_health(self, node_id, energy, trust, interference, link_weight):
        health = (
            (energy / 100) * 0.3 +
            trust * 0.25 +
            (1 - interference) * 0.25 +
            link_weight * 0.2
        ) * 100
        
        self.node_health_scores[node_id] = round(max(0, min(100, health)), 2)
        self.total_updates += 1
        return self.node_health_scores[node_id]

    def find_optimal_route(self, source_node):
        available_nodes = [n for n in self.node_health_scores.keys() if n != source_node]
        if not available_nodes:
            return [source_node]
        
        sorted_nodes = sorted(available_nodes, key=lambda x: self.node_health_scores[x], reverse=True)
        optimal_route = sorted_nodes[:2]
        
        if source_node in self.routing_table and self.routing_table[source_node] != optimal_route[0]:
            self.route_changes += 1
        
        self.routing_table[source_node] = optimal_route[0]
        return optimal_route

    def get_routing_efficiency(self):
        if len(self.node_health_scores) == 0:
            return 0.0
            
        avg_health = np.mean(list(self.node_health_scores.values()))
        
        if self.total_updates > 0:
            change_rate = self.route_changes / max(1, self.total_updates)
            route_penalty = np.exp(-change_rate * 10)
        else:
            route_penalty = 1.0
        
        efficiency = (avg_health / 100) * route_penalty
        return round(max(0, min(100, efficiency * 100)), 2)


print("="*60)
print("Testing Adaptive Router - Routing Efficiency Calculation")
print("="*60)

router = AdaptiveRouter(num_nodes=5)

# Test 1: All nodes healthy
print("\n📊 Test 1: All nodes healthy")
for i in range(5):
    health = router.update_node_health(f"node_{i}", 100, 1.0, 0, 1.0)
    print(f"  node_{i}: {health}%")

efficiency = router.get_routing_efficiency()
print(f"✅ Routing Efficiency: {efficiency}%")
print(f"   Route changes: {router.route_changes}, Total updates: {router.total_updates}")
assert 95 <= efficiency <= 100, f"Expected ~100%, got {efficiency}%"

# Test 2: One node degrading
print("\n📊 Test 2: One node degrading (node_0)")
router.update_node_health("node_0", 50, 0.6, 1, 0.5)
efficiency = router.get_routing_efficiency()
print(f"✅ Routing Efficiency: {efficiency}%")
print(f"   Average health: {np.mean(list(router.node_health_scores.values())):.2f}%")
assert 70 <= efficiency <= 95, f"Expected 70-95%, got {efficiency}%"

# Test 3: Multiple route changes
print("\n📊 Test 3: Simulating route changes")
for cycle in range(20):
    for i in range(5):
        # Simulate varying conditions
        energy = 100 - (cycle * 2)
        trust = 0.7 + (0.3 * np.sin(cycle + i))
        interference = 1 if (cycle + i) % 7 == 0 else 0
        link_weight = 0.8 + (0.2 * np.cos(cycle))
        
        router.update_node_health(f"node_{i}", max(20, energy), trust, interference, link_weight)
        router.find_optimal_route(f"node_{i}")

efficiency = router.get_routing_efficiency()
print(f"✅ Routing Efficiency: {efficiency}%")
print(f"   Route changes: {router.route_changes}, Total updates: {router.total_updates}")
print(f"   Change rate: {router.route_changes/router.total_updates:.4f}")
assert 0 <= efficiency <= 100, f"Efficiency out of bounds: {efficiency}%"

# Test 4: Extreme case - all nodes failing
print("\n📊 Test 4: All nodes failing")
for i in range(5):
    router.update_node_health(f"node_{i}", 10, 0.1, 1, 0.2)

efficiency = router.get_routing_efficiency()
print(f"✅ Routing Efficiency: {efficiency}%")
print(f"   Average health: {np.mean(list(router.node_health_scores.values())):.2f}%")
assert 0 <= efficiency <= 30, f"Expected low efficiency, got {efficiency}%"

# Test 5: Recovery scenario
print("\n📊 Test 5: Recovery scenario")
for i in range(5):
    router.update_node_health(f"node_{i}", 90, 0.95, 0, 0.9)

efficiency = router.get_routing_efficiency()
print(f"✅ Routing Efficiency: {efficiency}%")
print(f"   Average health: {np.mean(list(router.node_health_scores.values())):.2f}%")

print("\n" + "="*60)
print("✅ ALL TESTS PASSED!")
print("="*60)
print("\n📈 Summary:")
print(f"  • Routing efficiency always stays in 0-100% range")
print(f"  • Health calculation properly normalized")
print(f"  • Route change penalty uses exponential decay")
print(f"  • System handles extreme cases correctly")
