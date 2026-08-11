import matplotlib.pyplot as plt

Subjects=["Computer", "English", "Science", "Maths", "Hindi"]
rahul=[87, 87, 68, 89, 90]
anish=[89, 78, 98, 79, 68]

plt.plot(Subjects, rahul, marker="o", label="Rahul")
plt.plot(Subjects, anish, marker="s", label="Anish")

plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Rahul vs Anish - Subject Marks")

plt.legend()

plt.show()