import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("student_performance.csv")

# Bar chart: average score by subject
average_score_by_subject = df.groupby("subject")["score"].mean()

plt.figure(figsize=(8, 5))
average_score_by_subject.plot(kind="bar", color=["skyblue", "lightgreen", "salmon"])
plt.title("Average Score by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Score")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.close()

# Line chart: scores of students in dataset order
plt.figure(figsize=(8, 5))
plt.plot(df["student_name"], df["score"], marker="o", color="blue")
plt.title("Student Scores")
plt.xlabel("Student Name")
plt.ylabel("Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("line_chart.png")
plt.close()

# Probability question
passed_students = 30
total_students = 100
probability_of_passing = passed_students / total_students

print(f"Probability of passing = {passed_students}/{total_students} = {probability_of_passing}")
print(f"In percentage form, the probability of passing is {probability_of_passing * 100:.0f}%.")
print("In the context of the dataset, this means that out of every 100 students, about 30 students are expected to pass.")
print("Charts saved as bar_chart.png and line_chart.png")
