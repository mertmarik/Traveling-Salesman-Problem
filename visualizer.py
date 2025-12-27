import numpy as np
import matplotlib.pyplot as plt


def plot_route(x_coords, y_coords, route, start_city, distance, 
               algorithm_name, ax=None):
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 8))
    
    # Plot all cities
    ax.scatter(x_coords, y_coords, c='lightblue', s=100, 
               zorder=2, edgecolors='black', linewidth=1)
    
    # Draw route lines
    for i in range(len(route) - 1):
        city_from = int(route[i])
        city_to = int(route[i + 1])
        ax.plot([x_coords[city_from], x_coords[city_to]], 
                [y_coords[city_from], y_coords[city_to]], 
                'b-', alpha=0.6, linewidth=1.5, zorder=1)
    
    # Highlight start city
    start_idx = int(route[0])
    ax.scatter(x_coords[start_idx], y_coords[start_idx], 
               c='red', s=300, zorder=3, marker='*', 
               edgecolors='darkred', linewidth=2)
    
    # Add city numbers
    for i in range(len(x_coords)):
        ax.annotate(str(i + 1), (x_coords[i], y_coords[i]), 
                   fontsize=8, ha='center', va='center')
    
    # Title and labels
    ax.set_title(f'{algorithm_name} - Start City: {start_city}\n'
                f'Total Distance: {distance:.2f}', 
                fontsize=12, fontweight='bold')
    ax.set_xlabel('X Coordinate', fontsize=10)
    ax.set_ylabel('Y Coordinate', fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.set_aspect('equal', adjustable='box')


def create_comparison_table(results_dict):
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.axis('tight')
    ax.axis('off')
    
    # Prepare table data
    start_cities = sorted(results_dict['GA'].keys())
    
    # Header row
    headers = ['Start\nCity', 'GA\nDistance', 'NSGA-II\nDistance', 'Difference\n(GA - NSGA-II)', 'Best\nAlgorithm']
    
    # Data rows
    table_data = []
    ga_wins = 0
    nsga2_wins = 0
    
    for city_id in start_cities:
        ga_dist = results_dict['GA'][city_id]
        nsga2_dist = results_dict['NSGA2'][city_id]
        diff = ga_dist - nsga2_dist
        
        # Determine best algorithm
        if ga_dist < nsga2_dist:
            best_algo = 'GA ✓'
            ga_wins += 1
        elif nsga2_dist < ga_dist:
            best_algo = 'NSGA-II ✓'
            nsga2_wins += 1
        else:
            best_algo = 'Equal'
        
        table_data.append([
            f'City {city_id}',
            f'{ga_dist:.2f}',
            f'{nsga2_dist:.2f}',
            f'{diff:+.2f}',
            best_algo
        ])
    
    # Average row
    avg_ga = np.mean([results_dict['GA'][c] for c in start_cities])
    avg_nsga2 = np.mean([results_dict['NSGA2'][c] for c in start_cities])
    avg_diff = avg_ga - avg_nsga2
    
    table_data.append([
        'AVERAGE',
        f'{avg_ga:.2f}',
        f'{avg_nsga2:.2f}',
        f'{avg_diff:+.2f}',
        ''
    ])
    
    # Create table
    table = ax.table(cellText=table_data, colLabels=headers,
                    cellLoc='center', loc='center',
                    colWidths=[0.15, 0.15, 0.15, 0.2, 0.2])
    
    # Set table style
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1, 2.5)
    
    # Customize header row
    for i in range(len(headers)):
        cell = table[(0, i)]
        cell.set_facecolor('#4472C4')
        cell.set_text_props(weight='bold', color='white')
    
    # Customize data rows
    for i in range(1, len(table_data) + 1):
        for j in range(len(headers)):
            cell = table[(i, j)]
            
            # Highlight average row
            if i == len(table_data):
                cell.set_facecolor('#FFC000')
                cell.set_text_props(weight='bold')
            else:
                # Alternate row colors
                if i % 2 == 0:
                    cell.set_facecolor('#E7E6E6')
                else:
                    cell.set_facecolor('#FFFFFF')
            
            # Color best algorithm column
            if j == 4 and i < len(table_data):
                if 'GA ✓' in cell.get_text().get_text():
                    cell.set_facecolor('#C6EFCE')
                elif 'NSGA-II ✓' in cell.get_text().get_text():
                    cell.set_facecolor('#C6E0B4')
    
    # Title and summary info
    title_text = 'ALGORITHM PERFORMANCE COMPARISON'
    summary_text = f'\nGA Wins: {ga_wins}  |  NSGA-II Wins: {nsga2_wins}'
    
    if ga_wins > nsga2_wins:
        summary_text += f'  |  🏆 Overall Winner: GA'
    elif nsga2_wins > ga_wins:
        summary_text += f'  |  🏆 Overall Winner: NSGA-II'
    else:
        summary_text += f'  |  🏆 Equal Performance'
    
    plt.title(title_text + summary_text, 
             fontsize=14, fontweight='bold', pad=20)
    
    plt.savefig('tsp_comparison_table.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\n✓ Comparison table saved as 'tsp_comparison_table.png'")
