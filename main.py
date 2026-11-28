
import pandas as pd

# 1. Load public CSV dataset
url = "https://raw.githubusercontent.com/MakroMB/student-performance-analysis/main/data/student-mat.csv"

df = pd.read_csv(url, sep=";")

print("Original Dataset")
print(df.head())

print("\nDataset Shape:", df.shape)


# 2. Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())


# 3. Clean missing values

# Fill missing numerical values with median
for column in df.select_dtypes(include="number").columns:
    df[column] = df[column].fillna(df[column].median())

# Fill missing categorical values with mode
for column in df.select_dtypes(include="object").columns:
    mode_value = df[column].mode()

    if not mode_value.empty:
        df[column] = df[column].fillna(mode_value[0])


# Remove duplicate rows
df = df.drop_duplicates()


# 4. Add a derived column
# Average of first, second and final period grades

df["Average_Marks"] = df[["G1", "G2", "G3"]].mean(axis=1)

print("\nDerived Column Added: Average_Marks")


# 5. Answer 5 questions using Pandas


# Question 1:
# What is the average final grade in each school?

print("\nQ1: Average Final Grade per School")

school_average = df.groupby("school")["G3"].mean()

print(school_average.round(2))


# Question 2:
# What is the average mark for each study time group?

print("\nQ2: Average Marks per Study Time")

study_average = df.groupby("studytime")["Average_Marks"].mean()

print(study_average.round(2))


# Question 3:
# How many students passed in each school?
# Pass mark = 10 out of 20

print("\nQ3: Number of Passed Students per School")

passed_students = df[df["G3"] >= 10]

pass_count = passed_students.groupby("school").size()

print(pass_count)


# Question 4:
# Which students have absences greater than the average?

print("\nQ4: Students with Above-Average Absences")
average_absences = df["absences"].mean()
absent_students = df[df["absences"] > average_absences]
print(absent_students[["school", "age", "absences", "G3"]])
print("Average Absences:", round(average_absences, 2))
print("\nQ5: Average Final Grade by Gender")
gender_average = df.groupby("sex")["G3"].mean()
print(gender_average.round(2))
df.to_csv("clean.csv", index=False)
print("\nCleaned dataset saved as clean.csv")
print("\nFinal Dataset Shape:", df.shape)
