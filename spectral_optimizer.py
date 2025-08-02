from abc import ABC, abstractmethod
import math
from typing import List, Dict, Any, Tuple
import matplotlib.pyplot as plt
import os

class SpectralOptimizer(ABC):
    """
    Abstract base class for spectral optimization methodology.
    Transforms discrete optimization problems into continuous series, applies spectral windows,
    validates convergence, and constructs solutions in O(n) time.

    Parameters:
    - target_k: Target numerical value (e.g., distance, value, prime count).
    - plot_dir: Directory to save convergence plots (optional).
    - damping: Damping factor for solution weighting (default: 0.1).
    """

    def __init__(self, target_k: float, plot_dir: str = "plots", damping: float = 0.1):
        self.target_k = target_k
        self.base_scale = target_k * 0.05  # Tighter initial scale
        self.damping = damping
        self.windows = {
            'triangle': self._triangle_window,
            'gaussian': self._gaussian_window,
            'sinc': self._sinc_window,
            'staircase': self._staircase_window
        }
        self.plot_dir = plot_dir
        os.makedirs(plot_dir, exist_ok=True)

    def _triangle_window(self, deviation: float) -> float:
        arg = math.pi * deviation / self.base_scale if self.base_scale != 0 else 0
        return (math.sin(arg) / arg) ** 2 if arg != 0 else 1.0

    def _gaussian_window(self, deviation: float) -> float:
        return math.exp(-(deviation ** 2) / (2 * self.base_scale ** 2)) if self.base_scale != 0 else (1.0 if deviation == 0 else 0.0)

    def _sinc_window(self, deviation: float) -> float:
        arg = math.pi * deviation / self.base_scale if self.base_scale != 0 else 0
        return math.sin(arg) / arg if arg != 0 else 1.0

    def _staircase_window(self, deviation: float) -> float:
        total = 0.0
        for step in [1, 2]:
            arg = math.pi * deviation / (self.base_scale * step) if self.base_scale != 0 else 0
            total += (math.sin(arg) / arg if arg != 0 else 1.0) / step
        return total / 2

    def apply_windows(self, candidates: List[Tuple[Any, float]]) -> Dict[str, Dict]:
        results = {}
        for name, func in self.windows.items():
            best_score = float('inf')
            best_solution = None
            best_value = None
            for solution, value in candidates:
                deviation = value - self.target_k
                window_value = func(deviation)
                if name in ['sinc', 'staircase']:  # Adaptation: Take abs to avoid negative lobes
                    window_value = abs(window_value)
                weight = window_value * math.exp(-self.damping * abs(deviation) / self.base_scale)
                score = abs(deviation) / (weight + 1e-10)
                if score < best_score:
                    best_score = score
                    best_solution = solution
                    best_value = value
            error = abs(best_value - self.target_k) / self.target_k * 100 if best_value is not None else 100.0
            results[name] = {'solution': best_solution, 'value': best_value, 'error': error, 'spectral_score': best_score}
        return results

    def analyze_convergence(self, results: Dict[str, Dict], problem_name: str) -> Dict:
        errors = [r['error'] for r in results.values() if r['error'] is not None]
        values = [r['value'] for r in results.values() if r['value'] is not None]
        if not errors:
            return {'mean_error': 100.0, 'error_deviation': 0.0, 'value_deviation': 0.0, 'quality': 'LOW'}
        mean_error = sum(errors) / len(errors)
        error_deviation = max(errors) - min(errors)
        value_deviation = max(values) - min(values) if values else 0.0
        quality = (
            "EXCELLENT" if error_deviation < 0.1 else
            "HIGH" if error_deviation < 1.0 else
            "MEDIUM" if error_deviation < 5.0 else
            "LOW"
        )
        # Plot convergence
        if values:
            plt.figure(figsize=(8, 6))
            plt.bar(results.keys(), errors, color='skyblue')
            plt.axhline(mean_error, color='red', linestyle='--', label=f'Mean Error: {mean_error:.3f}%')
            plt.title(f'Convergence for {problem_name}')
            plt.xlabel('Window')
            plt.ylabel('Error (%)')
            plt.legend()
            plt.savefig(os.path.join(self.plot_dir, f'{problem_name}_convergence.png'))
            plt.close()
        return {'mean_error': mean_error, 'error_deviation': error_deviation, 'value_deviation': value_deviation, 'quality': quality}

    def plot_windows(self, problem_name: str):
        """Plot window functions for visualization."""
        x = [i for i in range(-50, 51)]
        plt.figure(figsize=(10, 6))
        for name, func in self.windows.items():
            y = [func(dev) for dev in x]
            plt.plot(x, y, label=name)
        plt.title(f'Spectral Windows for {problem_name} (Scale={self.base_scale:.1f})')
        plt.xlabel('Deviation from Target')
        plt.ylabel('Weight')
        plt.legend()
        plt.grid(True)
        plt.savefig(os.path.join(self.plot_dir, f'{problem_name}_windows.png'))
        plt.close()

    def run(self, problem_name: str, max_tune_attempts: int = 5) -> Tuple[Dict[str, Dict], Dict, Any]:
        attempt = 0
        original_scale = self.base_scale
        scales = [self.target_k * f for f in [0.05, 0.025, 0.0125, 0.00625, 0.003125]]  # Finer scale range
        while attempt < max_tune_attempts:
            self.base_scale = scales[attempt]
            candidates = self.generate_candidates()
            results = self.apply_windows(candidates)
            analysis = self.analyze_convergence(results, problem_name)
            if analysis['error_deviation'] < 0.1:
                best_window = min(results, key=lambda w: results[w]['error'])
                best_solution = results[best_window]['solution']
                lookup = self.build_lookup(best_solution)
                constructed = self.construct_solution(lookup)
                self.plot_windows(problem_name)
                self.base_scale = original_scale
                return results, analysis, constructed
            attempt += 1
            print(f"Tuning scale to {self.base_scale:.1f} for better convergence (attempt {attempt}/{max_tune_attempts})")
        self.base_scale = original_scale
        print(f"Failed to converge after {max_tune_attempts} attempts")
        return results, analysis, None

    @abstractmethod
    def generate_candidates(self) -> List[Tuple[Any, float]]:
        pass

    @abstractmethod
    def build_lookup(self, best_solution: Any) -> Dict:
        pass

    @abstractmethod
    def construct_solution(self, lookup: Dict) -> Any:
        pass
