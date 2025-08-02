import pandas as pd
from itertools import permutations
from typing import List, Dict, Tuple
from spectral_optimizer import SpectralOptimizer

class SpectralTSP(SpectralOptimizer):
    def __init__(self, csv_file: str, target_k: float):
        super().__init__(target_k, plot_dir="plots", damping=0.2)
        self.df = pd.read_csv(csv_file, index_col='city')
        self.cities = list(self.df.columns)
        self.n = len(self.cities)
        self.base_scale = target_k * 0.05

    def generate_candidates(self) -> List[Tuple[List[str], float]]:
        candidates = []
        start_city = self.cities[0]
        other_cities = [c for c in self.cities if c != start_city]
        for perm in permutations(other_cities):
            cycle = [start_city] + list(perm) + [start_city]
            distance = sum(self.df.loc[cycle[i], cycle[i+1]] for i in range(len(cycle)-1))
            if abs(distance - self.target_k) <= self.target_k * 0.1:
                candidates.append((cycle, distance))
        return candidates

    def build_lookup(self, best_solution: List[str]) -> Dict[str, str]:
        lookup = {}
        for i in range(len(best_solution) - 1):
            lookup[best_solution[i]] = best_solution[i+1]
        return lookup

    def construct_solution(self, lookup: Dict[str, str]) -> Tuple[List[str], float]:
        path = [self.cities[0]]
        current = self.cities[0]
        visited = {current}
        distance = 0.0
        while len(visited) < self.n:
            next_city = lookup.get(current)
            if next_city and next_city not in visited:
                distance += self.df.loc[current, next_city]
                path.append(next_city)
                visited.add(next_city)
                current = next_city
            else:
                unvisited = set(self.cities) - visited
                if not unvisited:
                    break
                next_city = min(unvisited, key=lambda c: self.df.loc[current, c])
                distance += self.df.loc[current, next_city]
                path.append(next_city)
                visited.add(next_city)
                current = next_city
        distance += self.df.loc[current, path[0]]
        path.append(path[0])
        return path, distance

def run_demo():
    print("TSP SPECTRAL OPTIMIZATION DEMO")
    print(f"Target distance: 103 | Cities: 6")
    tsp = SpectralTSP('tsp_data_6cities.csv', target_k=103)
    results, analysis, constructed = tsp.run("TSP")
    print("\nResults:")
    print("-" * 60)
    print(f"{'Window':<10} {'Path (first 4)':<20} {'Distance':<10} {'Error (%)':<10} {'Spectral Score':<15}")
    print("-" * 60)
    for window, res in results.items():
        path_str = '→'.join(res['solution'][:4]) + '...' if res['solution'] else 'None'
        print(f"{window:<10} {path_str:<20} {res['value']:<10.1f} {res['error']:<10.3f} {res['spectral_score']:<15.3f}")
    print("\nConvergence Analysis:")
    print(f"Mean Error: {analysis['mean_error']:.3f}%")
    print(f"Error Deviation: {analysis['error_deviation']:.3f}%")
    print(f"Quality: {analysis['quality']}")
    print(f"Plots saved in {tsp.plot_dir}/")
    
    # Benchmark Results
    achieved = results['triangle']['value']
    error = analysis['mean_error']
    print("\nBenchmark Results:")
    print("=" * 60)
    print(f"{'Target Distance':<20} {'Achieved Distance':<20} {'Error (%)':<10}")
    print("-" * 60)
    print(f"{103:<20} {achieved:<20.1f} {error:<10.3f}")
    
    return results, analysis
