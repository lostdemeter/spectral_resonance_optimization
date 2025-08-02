from typing import List, Dict, Tuple
import math
import random
from spectral_optimizer import SpectralOptimizer

class SpectralPrime(SpectralOptimizer):
    """
    Spectral optimization for generating sequences with a target number of primes.
    Generates candidate sequences, weights them by prime count deviation,
    selects the best, and constructs via a lookup of positions to numbers.
    """

    def __init__(self, sequence_length: int, target_k: float, max_value: int = 30):
        super().__init__(target_k)
        self.sequence_length = sequence_length
        self.max_value = max_value
        self.primes = self._generate_primes(max_value)  # Precompute primes

    def _generate_primes(self, max_n: int) -> List[int]:
        """Generate primes up to max_n using Sieve of Eratosthenes."""
        if max_n < 2:
            return []
        sieve = [True] * (max_n + 1)
        sieve[0] = sieve[1] = False
        for i in range(2, int(math.sqrt(max_n)) + 1):
            if sieve[i]:
                for j in range(i*i, max_n + 1, i):
                    sieve[j] = False
        return [i for i in range(2, max_n + 1) if sieve[i]]

    def _count_primes(self, sequence: List[int]) -> int:
        """Count primes in a sequence."""
        return sum(1 for num in sequence if num in self.primes)

    def generate_candidates(self) -> List[Tuple[List[int], float]]:
        """Generate candidate sequences and their prime counts."""
        candidates = []
        num_candidates = 200  # Fixed number for demo
        for _ in range(num_candidates):
            sequence = [random.randint(1, self.max_value) for _ in range(self.sequence_length)]
            prime_count = self._count_primes(sequence)
            candidates.append((sequence, prime_count))
        return candidates

    def build_lookup(self, best_solution: List[int]) -> Dict[int, int]:
        """Build lookup: position -> number in sequence."""
        lookup = {pos: num for pos, num in enumerate(best_solution)}
        return lookup

    def construct_solution(self, lookup: Dict[int, int]) -> Tuple[List[int], float]:
        """Construct sequence in O(n) using lookup."""
        sequence = []
        for pos in range(self.sequence_length):
            sequence.append(lookup[pos])
        prime_count = self._count_primes(sequence)
        return sequence, prime_count

def run_demo():
    print("PRIME SEQUENCE SPECTRAL OPTIMIZATION DEMO")
    print(f"Target prime count: 5 | Sequence length: 8 | Max value: 30")
    prime = SpectralPrime(sequence_length=8, target_k=5)
    results, analysis, constructed = prime.run("Prime Sequences")
    print("\nResults:")
    print("-" * 60)
    print(f"{'Window':<10} {'Sequence (first 5)':<20} {'Primes':<10} {'Error (%)':<10} {'Spectral Score':<15}")
    print("-" * 60)
    for window, res in results.items():
        seq_str = str(res['solution'][:5])[:-1] + '...]' if res['solution'] else 'None'
        print(f"{window:<10} {seq_str:<20} {res['value']:<10.1f} {res['error']:<10.3f} {res['spectral_score']:<15.3f}")
    print("\nConvergence Analysis:")
    print(f"Mean Error: {analysis['mean_error']:.3f}%")
    print(f"Error Deviation: {analysis['error_deviation']:.3f}%")
    print(f"Quality: {analysis['quality']}")
    print(f"Plots saved in {prime.plot_dir}/")
    
    # Benchmark Results
    achieved = results['triangle']['value']
    error = analysis['mean_error']
    print("\nBenchmark Results:")
    print("=" * 60)
    print(f"{'Target Primes':<20} {'Achieved Primes':<20} {'Error (%)':<10}")
    print("-" * 60)
    print(f"{5:<20} {achieved:<20.1f} {error:<10.3f}")
    
    return results, analysis

if __name__ == "__main__":
    run_demo()
