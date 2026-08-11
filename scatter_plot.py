import matplotlib.pyplot as plt

hours=[1,2, 3, 4, 5, 6, 7, 8]
marks=[45, 50, 55, 60, 65, 72, 80, 88]

plt.scatter(hours, marks)

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")

plt.show()