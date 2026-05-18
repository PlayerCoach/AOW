import os
import matplotlib.pyplot as plt
import pandas as pd

if not os.path.exists("lab4_plots"):
    os.makedirs("lab4_plots")

problemy = ["dtlz2", "dtlz3", "dtlz4"]

for prob in problemy:
    plik_pymoo = f"{prob}_metrics.csv"
    df_pymoo = pd.read_csv(plik_pymoo)

    plik_matlab = f"{prob}_matlab_metrics.csv"
    raw_matlab = pd.read_csv(plik_matlab, header=None)

    df_matlab = pd.DataFrame(
        {
            "Generation": raw_matlab.iloc[:, 0],
            "GD": raw_matlab.iloc[:, 1],
            "IGD": raw_matlab.iloc[:, 2],
            "HV": raw_matlab.iloc[:, 3],
        }
    )

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    metryki = ["GD", "IGD", "HV"]

    for i, m in enumerate(metryki):
        axes[i].plot(
            df_pymoo["Generation"], df_pymoo[m], label="pymoo", linewidth=2
        )
        axes[i].plot(
            df_matlab["Generation"], df_matlab[m], label="PlatEMO", linewidth=2
        )
        axes[i].set_title(m)
        axes[i].set_xlabel("Pokolenie")
        axes[i].grid(True, alpha=0.3)

    axes[0].set_ylabel("Wartość")
    axes[0].legend()
    fig.suptitle(f"{prob.upper()} - porównanie pymoo vs PlatEMO")
    fig.tight_layout()

    sciezka_wykresu = f"lab4_plots/{prob}_comparison.png"
    fig.savefig(sciezka_wykresu, dpi=200)
    plt.close(fig)
    print(f"Zrobiono wykres dla: {prob}")