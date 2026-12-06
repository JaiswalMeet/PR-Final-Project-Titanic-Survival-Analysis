import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("titanic")

print("First 5 rows:")
print(df.head())

print("\nShape of dataset:")
print(df.shape)

print("\nDataset Info:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

df["age"] = df["age"].fillna(df["age"].median())
df["age"] = df["age"].astype(int)
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])

print("\nDuplicate rows:", df.duplicated().sum())
df.drop_duplicates(inplace=True)

print("\nTotal Passengers:", df["survived"].count())
print("Total Survived:", df["survived"].sum())
print("Average Age:", df["age"].mean())
print("Max Fare:", df["fare"].max())
print("Min Fare:", df["fare"].min())

survived_count = df[df["survived"] == 1]["survived"].count()
not_survived_count = df[df["survived"] == 0]["survived"].count()

plt.pie([not_survived_count, survived_count],
        labels=["Not Survived", "Survived"],
        colors=["red", "green"],
        autopct="%1.1f%%",
        startangle=90)
plt.title("Titanic Survival Distribution")
plt.savefig("chart1.png")
plt.show()

sns.set(style="darkgrid")

sns.barplot(x="sex", y="survived", data=df)
plt.title("Survival Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Rate")
plt.savefig("chart2.png")
plt.show()

sns.barplot(x="pclass", y="survived", data=df)
plt.title("Survival Rate by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")
plt.savefig("chart3.png")
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(df["age"], df["fare"], color="blue")
plt.title("Age vs Fare")
plt.xlabel("Age")
plt.ylabel("Fare")
plt.grid(True)
plt.savefig("chart4.png")
plt.show()