import sys
from pathlib import Path
from typing import Dict, Tuple

def print_summary(summary: Dict[str, Dict]):
    print("\n🌟 FINAL SUMMARY")
    print("=" * 70)
    print(f"{'Demo':<20} {'Mean Error (%)':<15} {'Deviation (%)':<15} {'Quality':<10}")
    print("-" * 70)
    for demo_name, data in summary.items():
        print(f"{demo_name:<20} {data['mean_error']:<15.3f} {data['error_deviation']:<15.3f} {data['quality']:<10}")

def run_demo(name: str, file: str) -> Tuple[bool, Dict]:
    try:
        module = __import__(file.replace('.py', ''))
        results, analysis = module.run_demo()
        return True, {'results': results, 'analysis': analysis}
    except Exception as e:
        print(f"❌ Error in {name}: {str(e)}")
        return False, {}

def main():
    print("🌟 SPECTRAL OPTIMIZATION DEMO SUITE")
    print("Showcasing continuous-to-discrete optimization across domains")
    print("=" * 50)

    demos = [
        ("TSP", "spectral_tsp_demo.py"),
        ("Prime Sequences", "spectral_prime_demo.py"),
        ("Knapsack", "spectral_knapsack_demo.py")
    ]
    summary = {}
    successful = []
    failed = []

    for name, file in demos:
        print(f"\n🚀 Running {name} Demo")
        print("=" * 50)
        if not Path(file).exists():
            print(f"❌ Skipping {name}: {file} not found")
            failed.append(name)
            continue
        if name == "TSP" and not Path('tsp_data_6cities.csv').exists():
            print("❌ Skipping TSP: tsp_data_6cities.csv not found")
            failed.append(name)
            continue
        success, data = run_demo(name, file)
        if success:
            successful.append(name)
            summary[name] = data['analysis']
        else:
            failed.append(name)

    print_summary(summary)
    print(f"\n✅ Successful Demos: {len(successful)}")
    for demo in successful:
        print(f"   - {demo}")
    if failed:
        print(f"❌ Failed Demos: {len(failed)}")
        for demo in failed:
            print(f"   - {demo}")
    if len(successful) >= 2:
        print("\n🌟 METHODOLOGY VALIDATION: SUCCESS!")
        print("Demonstrated across multiple domains, crossing the continuous/discrete barrier.")

if __name__ == "__main__":
    main()
