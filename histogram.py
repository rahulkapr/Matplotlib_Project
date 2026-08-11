import matplotlib.pyplot as plt

ages = [
    18, 19, 20, 18, 21, 19, 20, 22, 18, 19,
    21, 20, 18, 22, 23, 19, 20, 21, 18, 19,
    22, 20, 21, 19, 18, 20, 22, 21, 19, 20
]

# Create histogram
counts, bins, patches = plt.hist(
    ages,
    bins=5,
    rwidth=0.8,
    edgecolor="black",
    linewidth=1.2
)

# Add values on top of each bar
for count, bin_edge, patch in zip(counts, bins[:-1], patches):
    plt.text(
        patch.get_x() + patch.get_width() / 2,
        count,
        int(count),
        ha="center",
        va="bottom"
    )

# Labels
plt.xlabel("Age")
plt.ylabel("Number of Students")

# Title
plt.title("Age Distribution of Students")

# Add grid
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Display
plt.show()