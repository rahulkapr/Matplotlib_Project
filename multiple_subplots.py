import matplotlib.pyplot as plt

#Data
months=["Jan", "Feb", "Mar", "Apr", "May"]
sales=[10, 15, 12, 20, 25]

expenses= [8, 10, 11, 15, 18]

hours= [2, 3, 4, 5, 6]
marks=[50, 55, 65, 75, 85]

categories=["Food", "Travel", "Study", "Others"]
spending=[30, 20, 35, 15]


#create 2 rows x 2 columns
fig, axes = plt.subplots(2, 2, figsize=(10, 8))


#1 Line Plot
axes[0, 0].plot(months, sales, marker="o")
axes[0, 0].set_title("Monthly Sales")
axes[0, 0].set_xlabel("Months")
axes[0, 0].set_ylabel("Sales")



# 2. Bar Chart
axes[0, 1].bar(months, expenses)
axes[0, 1].set_title("Monthly Expenses")
axes[0, 1].set_xlabel("Months")
axes[0, 1].set_ylabel("Expenses")


# 3. Scatter Plot
axes[1, 0].scatter(hours, marks)
axes[1, 0].set_title("Study Hours vs Marks")
axes[1, 0].set_xlabel("Study Hours")
axes[1, 0].set_ylabel("Marks")

#4. Pie Chart
axes[1, 1].pie(spending, labels=categories, autopct="%1.1f%%")
axes[1, 1].set_title("Spending Distribution")

# Adjust spacing
plt.tight_layout()

# Display the complete figure
plt.show()

