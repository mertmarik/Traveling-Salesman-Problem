import numpy as np
from pymoo.core.problem import Problem


class TSPProblem(Problem):

    
    def __init__(self, distance_matrix, start_city=0):

        self.distance_matrix = distance_matrix
        self.start_city = start_city
        self.n_cities = len(distance_matrix)
        
        # Problem definition: n_var = number of cities - 1 (start city is fixed)
        super().__init__(
            n_var=self.n_cities - 1,
            n_obj=1,  # Single objective: minimize total distance
            n_constr=0,
            xl=0,
            xu=self.n_cities - 1,
            type_var=int
        )
    
    def _evaluate(self, X, out, *args, **kwargs):
        # Calculate total distance for each solution
        total_distances = []
        
        for route in X:
            # Add start city
            full_route = self._create_full_route(route)
            
            # Calculate total distance
            total_dist = self._calculate_route_distance(full_route)
            total_distances.append(total_dist)
        
        out["F"] = np.array(total_distances).reshape(-1, 1)
    
    def _create_full_route(self, partial_route):
        # Exclude start city and set remaining cities
        other_cities = [i for i in range(self.n_cities) if i != self.start_city]
        
        # Convert partial route to full city indices
        full_route = [self.start_city]
        for idx in partial_route:
            if 0 <= idx < len(other_cities):
                full_route.append(other_cities[int(idx)])
        
        # Return to start city
        full_route.append(self.start_city)
        
        return np.array(full_route)
    
    def _calculate_route_distance(self, route):
        total_distance = 0
        for i in range(len(route) - 1):
            from_city = int(route[i])
            to_city = int(route[i + 1])
            total_distance += self.distance_matrix[from_city][to_city]
        
        return total_distance
