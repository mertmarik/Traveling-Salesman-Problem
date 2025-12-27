from pymoo.algorithms.soo.nonconvex.ga import GA
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.operators.crossover.ox import OrderCrossover
from pymoo.operators.mutation.inversion import InversionMutation
from pymoo.operators.sampling.rnd import PermutationRandomSampling
from pymoo.optimize import minimize
from pymoo.termination import get_termination

from tsp_problem import TSPProblem


def solve_tsp_with_algorithm(distance_matrix, start_city, algorithm_name='GA', 
                             population_size=100, n_generations=200):
    # Create problem instance
    problem = TSPProblem(distance_matrix, start_city)
    
    # Operators
    sampling = PermutationRandomSampling()
    crossover = OrderCrossover()
    mutation = InversionMutation()
    
    # Algorithm selection
    if algorithm_name == 'GA':
        algorithm = GA(
            pop_size=population_size,
            sampling=sampling,
            crossover=crossover,
            mutation=mutation,
            eliminate_duplicates=True
        )
    elif algorithm_name == 'NSGA2':
        algorithm = NSGA2(
            pop_size=population_size,
            sampling=sampling,
            crossover=crossover,
            mutation=mutation,
            eliminate_duplicates=True
        )
    else:
        raise ValueError(f"Unknown algorithm: {algorithm_name}")
    
    # Termination criterion
    termination = get_termination("n_gen", n_generations)
    
    # Run optimization
    result = minimize(
        problem,
        algorithm,
        termination,
        verbose=False,
        seed=42
    )
    
    # Get best solution
    best_partial_route = result.X
    best_route = problem._create_full_route(best_partial_route)
    best_distance = result.F[0]
    
    return best_route, best_distance
