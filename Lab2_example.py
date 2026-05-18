# przykład 2026


from pymoo.problems import get_problem
from pymoo.optimize import minimize
from pymoo.algorithms.soo.nonconvex.ga import GA
from pymoo.termination import get_termination
from pymoo.visualization.fitness_landscape import FitnessLandscape
import matplotlib.pyplot as plt
from pymoo.config import Config
Config.warnings['not_compiled'] = False

# Set up the 1A problem's object
problem = get_problem("schwefel")


# Get colormap  - to avoid misconfiguration problem between pymoo and matplotlib (if you do not have such error just
# remove the line below and references to cmap parameters later on
cmap = plt.get_cmap("viridis")
FitnessLandscape(problem, title="The problem, fitness landscape - surface", angle=(45, 45), _type="surface", cmap=cmap).show() #shows the landscape of the objective function (as surface)

# Set up the algorithm's object 
algorithm = GA(pop_size=150) # create Genetic Algorithm with population size = 150

no_gen = 100
# Define termination: stop after no_gen generations
termination = get_termination("n_gen", no_gen) # set an object for termination

# Run the pymoo optimization (by running the minimize() function)
res = minimize(
    problem=problem, #set the problem object
    algorithm=algorithm, #set the algorithm object
    termination=termination, # set the termination condition
    verbose=False # the output should be printed during the optimization runs
)

# Output the best solution found
print("Best solution found for ", no_gen, " generations:")
print("Decision variables: x1=", res.X[0], " x2=", res.X[1]) # decision variables' optimal values
print("Objective function F(X)=", res.F[0]) # objective functions' optimal values (here just one objective!)

