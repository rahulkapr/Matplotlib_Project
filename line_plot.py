import matplotlib.pyplot as plt 

subject=("Math", "Science", "Computer", "Nepali", "English", "Economics")
marks=[87, 97, 87, 68, 78, 99]

plt.plot(subject, marks, marker="o")

plt.title("Student Marks")
plt.xlabel("Subject")
plt.ylabel("Marks")


plt.show()






