import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Portuguese student dataset
df = pd.read_csv(r"C:\Users\admin\OneDrive\Desktop\student\student-por.csv", sep=";", engine="python", quoting=3)

df["G1"] = df["G1"].str.replace('"', '').astype(int)
df["G2"] = df["G2"].str.replace('"', '').astype(int)
df["G3"] = df["G3"].str.replace('"', '').astype(int)

print("First 5 rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

print("\nShape after removing duplicates:")
print(df.shape)

print("\nAverage Final Grade (G3):")
print(df["G3"].mean())

high_scores = (df["G3"] > 15).sum()

print("\nStudents scoring above 15:")
print(high_scores)

correlation = df["studytime"].corr(df["G3"])

print("\nCorrelation between Study Time and Final Grade:")
print(correlation)

gender_avg = df.groupby("sex")["G3"].mean()

print("\nAverage Score by Gender:")
print(gender_avg)

plt.hist(df["G3"], bins=20)
plt.title("Distribution of Final Grades")
plt.xlabel("Final Grade")
plt.ylabel("Number of Students")
plt.show()

plt.scatter(df["studytime"], df["G3"])
plt.title("Study Time vs Final Grade")
plt.xlabel("Study Time")
plt.ylabel("Final Grade")
plt.show()

gender_avg.plot(kind="bar")
plt.title("Average Score by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Final Grade")
plt.show()