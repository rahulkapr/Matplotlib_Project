import matplotlib.pyplot as plt

language=["Python", "C", "C++", "Java", "Javascript"]
students=[40, 57, 34, 54, 60]

plt.pie(students, labels=language, autopct="%1.1f%%")

plt.legend()

plt.title("Programming Language Preference")

plt.show()