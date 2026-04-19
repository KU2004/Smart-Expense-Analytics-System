import os
import matplotlib.pyplot as plt

def save_plot(fig, filename):
    os.makedirs("outputs/charts", exist_ok=True)
    fig.savefig(f"outputs/charts/{filename}")
    plt.close(fig)