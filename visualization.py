
import pandas as pd
import matplotlib.pyplot as plt


def generate_scatter_plot():

    # Read exported CSV
    df = pd.read_csv("exported_countries.csv")

    plt.figure(figsize=(10, 6))

    plt.scatter(
        df["population"],
        df["area"],
        color="blue",
        alpha=0.7,
        edgecolors="black"
    )

    plt.title(
        "Population vs Area of Countries",
        fontsize=15
    )

    plt.xlabel("Population", fontsize=12)

    plt.ylabel("Area (sq. km)", fontsize=12)

    plt.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()

    plt.savefig(
        "population_vs_area.png",
        dpi=300
    )

    print("Scatter plot generated successfully!")
    print("File: population_vs_area.png")

    plt.show()


if __name__ == "__main__":
    generate_scatter_plot()
