
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("students.csv")

total_students = len(df)
top_student = df.loc[df["Marks"].idxmax(), "Name"]
lowest_student = df.loc[df["Marks"].idxmin(), "Name"]
missing_values = df.isnull().sum()

print("STUDENT DATA")
print(df)
average = df["Marks"].mean()
highest = df["Marks"].max()
lowest = df["Marks"].min()

print("\nDATA ANALYSIS")
print("Total Students:", total_students)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)

print("Top Scorer:", top_student)
print("Lowest Scorer:", lowest_student)

print("\nMISSING VALUES")
print(missing_values)
plt.figure(figsize=(7, 5))
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks Analysis")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.savefig("bar_chart.png")
plt.show()

plt.figure(figsize=(7, 5))
plt.scatter(df["Age"], df["Marks"])
plt.title("Age vs Student Marks")
plt.xlabel("Age")
plt.ylabel("Marks")
plt.savefig("scatter_plot.png")
plt.show()
data = df[["Marks", "Age"]]
correlation = data.corr()

plt.figure(figsize=(6, 5))
sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Student Data Heatmap")
plt.savefig("heatmap.png")
plt.show()
print("\nAnalysis completed successfully!")
print("All graphs saved successfully!")
