# PR Final Project: Titanic Survival Analysis

## Project Overview
This project performs Exploratory Data Analysis (EDA) on the Titanic dataset to understand the key factors that influenced passenger survival. Using Python data analysis and visualization libraries, the script cleans the dataset, computes basic summary statistics, and creates visual charts to examine survival rates across gender, passenger class, age, and fare.

## Dataset
- **Source:** Built-in Titanic dataset from the Seaborn library (`sns.load_dataset("titanic")`), which mirrors the standard Kaggle Titanic dataset.
- **Key Features Used:** `survived`, `pclass`, `sex`, `age`, `fare`, and `embarked`.

## Tools & Libraries Used
- **Python**
- **Pandas:** For data inspection, cleaning, handling missing values, removing duplicates, and calculating aggregate statistics.
- **Matplotlib:** For plotting the survival distribution pie chart and the age vs. fare scatter plot.
- **Seaborn:** For loading the dataset and plotting survival rate bar charts.

## Key Steps Performed
1. **Data Inspection:** Displayed the first 5 rows, dataset shape, column data types (`info()`), statistical summary (`describe()`), and missing value counts.
2. **Data Cleaning:**
   - Filled missing `age` values with the median age and converted the column to integer type.
   - Filled missing `embarked` values with the mode (most frequent value).
   - Checked for and removed duplicate rows.
3. **Summary Statistics:** Calculated total passengers, total survivors, average age, maximum fare, and minimum fare.
4. **Data Visualizations:**
   - **Pie Chart:** Overall Titanic survival distribution (Survived vs. Not Survived).
   - **Bar Plot:** Survival rate by gender.
   - **Bar Plot:** Survival rate by passenger class (`pclass`).
   - **Scatter Plot:** Relationship between passenger age and fare.

## Assumptions
- The built-in Seaborn Titanic dataset is used instead of a local CSV file to avoid file path issues while keeping the same passenger data.
- Missing `age` values are replaced with the median age because the median is less affected by outliers, and ages are converted to whole numbers (`int`).
- Missing `embarked` values are filled using the mode since it is a categorical column.
- Duplicate records in the dataset are dropped before calculating statistics and plotting graphs so results are not skewed.
- In the `survived` column, `0` represents passengers who did not survive and `1` represents passengers who survived.

## How to Run
1. Install the required libraries:
   ```bash
   pip install pandas matplotlib seaborn

   ## Output Charts
![Survival Distribution](Chart1.png)
![Survival by Gender](Chart2.png)
![Survival by Class](Chart3.png)
![Age vs Fare](Chart4.png)