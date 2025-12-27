import warnings
import matplotlib.pyplot as plt

from data_loader import load_city_data, load_distance_matrix
from solver import solve_tsp_with_algorithm
from visualizer import plot_route, create_comparison_table

warnings.filterwarnings('ignore')

def main():
    print("=" * 70)
    print("TSP SOLVER - EVOLUTIONARY ALGORITHMS")
    print("=" * 70)
    print()
    
    # Load data
    print("Loading data...")
    city_ids, x_coords, y_coords = load_city_data()
    distance_matrix = load_distance_matrix()
    n_cities = len(city_ids)
    print(f"✓ {n_cities} cities loaded")
    print()
    
    # Start cities to test (1-based IDs)
    start_cities_ids = [1, 10, 20, 30, 40]
    
    # Algorithms to use
    algorithms = ['GA', 'NSGA2']
    
    # Dictionary to store results
    results_dict = {algo: {} for algo in algorithms}
    
    # For each algorithm
    for algorithm_name in algorithms:
        print(f"\n{'=' * 70}")
        print(f"ALGORITHM: {algorithm_name}")
        print(f"{'=' * 70}\n")
        
        # Create figure for visualization
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        axes = axes.flatten()
        
        # For each start city
        for idx, start_city_id in enumerate(start_cities_ids):
            start_city_idx = start_city_id - 1  # Convert to 0-based index
            
            print(f"Processing Start City: {start_city_id}...")
            
            # Solve TSP
            best_route, best_distance = solve_tsp_with_algorithm(
                distance_matrix, 
                start_city_idx, 
                algorithm_name=algorithm_name,
                population_size=100,
                n_generations=200
            )
            
            # Save result
            results_dict[algorithm_name][start_city_id] = best_distance
            
            print(f"  ✓ Best distance: {best_distance:.2f}")
            print(f"  ✓ Route: {' -> '.join(map(str, best_route + 1))}")
            print()
            
            # Visualize route
            plot_route(x_coords, y_coords, best_route, start_city_id, 
                      best_distance, algorithm_name, ax=axes[idx])
        
        # Remove last subplot (for 5 cities)
        fig.delaxes(axes[5])
        
        # Overall title
        fig.suptitle(f'TSP Solutions - {algorithm_name} Algorithm', 
                    fontsize=16, fontweight='bold', y=0.995)
        plt.tight_layout()
        plt.savefig(f'tsp_results_{algorithm_name}.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print(f"\n✓ {algorithm_name} results saved as 'tsp_results_{algorithm_name}.png'")
    
    # Create comparison table
    print("\n" + "=" * 70)
    print("CREATING COMPARISON TABLE...")
    print("=" * 70)
    create_comparison_table(results_dict)
    
    print("\n" + "=" * 70)
    print("ALL CALCULATIONS COMPLETED!")
    print("=" * 70)

# Run program
if __name__ == "__main__":
    main()