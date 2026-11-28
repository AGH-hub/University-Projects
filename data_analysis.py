import pandas as pd
import matplotlib.pyplot as plt


data = {
    "Student": ["Ali", "Sara", "Reza", "Mina", "Amir"],
    "Math": [18, 20, 15, 19, 17],
    "Science": [17, 19, 16, 20, 18],
    "English": [16, 18, 19, 17, 20]
}


df = pd.DataFrame(data)


df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

# Display the results
print("Student scores:")
print(df.to_string(index=False))

print("\nClass average:", round(df["Average"].mean(), 2))

best_student = df.loc[df["Average"].idxmax()]
print("Best student:", best_student["Student"])
print("Best average:", round(best_student["Average"], 2))


df.to_csv("student_scores.csv", index=False)


plt.figure(figsize=(8, 5))
plt.bar(df["Student"], df["Average"])
plt.title("Student Average Scores")
plt.xlabel("Student")
plt.ylabel("Average Score")
plt.ylim(0, 20)
plt.tight_layout()
plt.show()