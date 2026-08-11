import matplotlib.pyplot as plt

subject=["English", "Maths", "Science", "Computer","Nepali"]
marks=[97, 87, 80, 69, 78]

plt.bar(subject, marks)

plt.title("Subject Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")

for i in range(len(subject)):
    plt.text(i, marks[i], str(marks[i]), ha="center", va="bottom")

plt.show()