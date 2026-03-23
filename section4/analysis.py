import pandas as pd


df = pd.read_csv("student_performance.csv")

print("Complete Dataset:")
print(df)

print("\nFiltered Data: Students with score more than 85")
filtered_data = df[df["score"] > 85]
print(filtered_data)

print("\nGrouped Data: Average score by subject")
grouped_data = df.groupby("subject")["score"].mean().sort_values(ascending=False)
print(grouped_data)

print("\nSorted Data: Students sorted by score in descending order")
sorted_data = df.sort_values(by="score", ascending=False)
print(sorted_data[["student_name", "subject", "score"]])

top_subject = grouped_data.idxmax()
top_subject_score = grouped_data.max()

top_student = sorted_data.iloc[0]

print("\nInsights:")
print(f"1. The subject with the highest average score is {top_subject} with an average score of {top_subject_score:.2f}.")
print(f"2. The top performing student is {top_student['student_name']} from {top_student['subject']} with a score of {top_student['score']}.")
