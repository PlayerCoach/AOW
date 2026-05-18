import numpy as np
import pandas as pd
from pymoo.problems import get_problem
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.optimize import minimize
from pymoo.core.callback import Callback
from pymoo.indicators.gd import GD
from pymoo.indicators.igd import IGD
from pymoo.indicators.hv import Hypervolume

class MetricsLoggerCallback(Callback):
    def __init__(self, problem):
        super().__init__()
        self.problem = problem
        self.pf_true = problem.pareto_front()
        self.gd_indicator = GD(self.pf_true)
        self.igd_indicator = IGD(self.pf_true)
        self.hv_indicator = Hypervolume(ref_point=np.array([1.1, 1.1, 1.1]))
        self.history = []

    def notify(self, algorithm):
        F = algorithm.opt.get("F")
        gd = self.gd_indicator.do(F)
        igd = self.igd_indicator.do(F)
        hv = self.hv_indicator.do(F)
        self.history.append([algorithm.n_gen, gd, igd, hv])

problem_names = ["dtlz2", "dtlz3", "dtlz4"]

for name in problem_names:
    problem = get_problem(name, n_var=10, n_obj=3)
    algorithm = NSGA2(pop_size=100)
    callback = MetricsLoggerCallback(problem)
    
    minimize(
        problem,
        algorithm,
        termination=('n_gen', 100),
        callback=callback,
        seed=1,
        verbose=False
    )
    
    df = pd.DataFrame(callback.history, columns=["Generation", "GD", "IGD", "HV"])
    df.to_csv(f"{name}_metrics.csv", index=False)
    print(f"Saved: {name}_metrics.csv")