
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load student data
df = pd.read_csv("data/students.csv")

# Create charts folder
os.makedirs("charts", exist_ok=True)

# Set chart style
sns.set_theme(style="whitegrid")

# 1. Student grades analysis
subjects = ["python", "database", "networking"]
average_scores = df[subjects].mean()

plt.figure(figsize=(8, 5))
average_scores.plot(kind="bar", color="green")
plt.title("Average Student Scores")
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.tight_layout()
plt.savefig("charts/grades.png")
plt.close()

# 2. Gender distribution
plt.figure(figsize=(6, 5))
df["gender"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    colors=["green", "lightgreen"]
)
plt.title("Student Gender Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/gender.png")
plt.close()

# 3. Pass and fail analysis
df["average"] = df[subjects].mean(axis=1)
df["result"] = df["average"].apply(
    lambda score: "Pass" if score >= 50 else "Fail"
)

plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="result", hue="result",
              palette=["green", "lightgreen"], legend=False)
plt.title("Student Pass and Fail")
plt.xlabel("Result")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("charts/pass_fail.png")
plt.close()

# 4. Attendance analysis
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="name", y="attendance", color="green")
plt.title("Student Attendance")
plt.xlabel("Student Name")
plt.ylabel("Attendance (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/attendance.png")
plt.close()

# 5. Major distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="major", color="green")
plt.title("Students by Major")
plt.xlabel("Major")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("charts/major.png")
plt.close()

# Print summary
print("===== STUDENT DATA ANALYSIS =====")
print("Total Students:", len(df))
print("Average Score:", round(df["average"].mean(), 2))
print("Pass:", (df["result"] == "Pass").sum())
print("Fail:", (df["result"] == "Fail").sum())
print("Average Attendance:", round(df["attendance"].mean(), 2), "%")
print("Hello World")
print("Ke mk vinh ort")
print("Ke unblock ort")


print("\nCharts saved successfully in charts folder!")
