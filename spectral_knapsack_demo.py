from itertools import combinations
from typing import List, Dict, Tuple
from spectral_optimizer import SpectralOptimizer

class SpectralKnapsack(SpectralOptimizer):
    def __init__(self, items: List[Tuple[str, int, int]], capacity: int, target_k: float):
        super().__init__(target_k, plot_dir="plots", damping=0.1)
        self.items = items
        self.capacity = capacity
        self.n = len(items)
        self.base_scale = target_k * 0.05

    def generate_candidates(self) -> List[Tuple[List[Tuple[str, int, int]], float]]:
        candidates = []
        for r in range(self.n + 1):
            for combo in combinations(range(self.n), r):
                weight = sum(self.items[i][1] for i in combo)
                if weight <= self.capacity:
                    value = sum(self.items[i][2] for i in combo)
                    if value >= 0.75 * self.target_k:
                        selected_items = [self.items[i] for i in combo]
                        candidates.append((selected_items, value))
        return candidates

    def build_lookup(self, best_solution: List[Tuple[str, int, int]]) -> Dict[int, Tuple[str, int, int]]:
        return {i: item for i, item in enumerate(best_solution)}

    def construct_solution(self, lookup: Dict[int, Tuple[str, int, int]]) -> Tuple[List[Tuple[str, int, int]], float]:
        selected = []
        value = 0.0
        for i in range(len(lookup)):
            if i in lookup:
                item = lookup[i]
                selected.append(item)
                value += item[2]
        return selected, value

def run_demo():
    items = [
        ("Laptop", 5, 300), ("Camera", 3, 200), ("Books", 4, 80), ("Clothes", 2, 50),
        ("Phone", 1, 150), ("Tablet", 2, 180), ("Headphones", 1, 100), ("Charger", 1, 30)
    ]
    print("KNAPSACK SPECTRAL OPTIMIZATION DEMO")
    print(f"Target value: 400 | Capacity: 10 | Items: {len(items)}")
    knapsack = SpectralKnapsack(items, capacity=10, target_k=400)
    results, analysis, constructed = knapsack.run("Knapsack")
    print("\nResults:")
    print("-" * 60)
    print(f"{'Window':<10} {'Items (first 3)':<25} {'Value':<10} {'Error (%)':<10} {'Spectral Score':<15}")
    print("-" * 60)
    for window, res in results.items():
        items_str = ','.join(i[0] for i in res['solution'][:3]) + '...' if res['solution'] else 'None'
        print(f"{window:<10} {items_str:<25} {res['value']:<10.1f} {res['error']:<10.3f} {res['spectral_score']:<15.3f}")
    print("\nConvergence Analysis:")
    print(f"Mean Error: {analysis['mean_error']:.3f}%")
    print(f"Error Deviation: {analysis['error_deviation']:.3f}%")
    print(f"Quality: {analysis['quality']}")
    print(f"Plots saved in {knapsack.plot_dir}/")
    
    # Benchmark Results
    achieved = results['triangle']['value']
    error = analysis['mean_error']
    print("\nBenchmark Results:")
    print("=" * 60)
    print(f"{'Target Value':<20} {'Achieved Value':<20} {'Error (%)':<10}")
    print("-" * 60)
    print(f"{400:<20} {achieved:<20.1f} {error:<10.3f}")
    
    return results, analysis

if __name__ == "__main__":
    run_demo()
