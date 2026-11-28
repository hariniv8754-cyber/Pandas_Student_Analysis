
# Pandas Student Performance Analysis

## Project Description

This project uses Python and Pandas to analyze student performance data stored in a CSV file.

The program loads student data, cleans missing values, removes duplicate records, creates a new derived column, and answers five questions using Pandas groupby and filtering operations.

The cleaned dataset is saved as `clean.csv`.

## Objectives

- Load a CSV dataset into Pandas.
- Identify and handle missing values.
- Remove duplicate records.
- Create a derived column called `Average_Marks`.
- Perform data analysis using `groupby()`.
- Filter student records based on conditions.
- Save the cleaned dataset as `clean.csv`.

## Technologies Used

- Python
- Pandas
- CSV
- Visual Studio Code

## Project Structure

```text
Pandas_Student_Analysis/
│
├── main.py
├── students.csv
├── clean.csv
└── README.md
```

## Dataset Description

The dataset contains student information and academic marks.

| Column | Description |
|---|---|
| school | School name |
| sex | Student gender |
| age | Student age |
| studytime | Weekly study time category |
| absences | Number of school absences |
| G1 | First-period grade |
| G2 | Second-period grade |
| G3 | Final grade |

The sample dataset contains 20 student records.

## Installation

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

### Step 2: Install Pandas

Open the VS Code terminal and run:

```bash
python -m pip install pandas
```

## How to Run

1. Open the project folder in VS Code.
2. Make sure `main.py` and `students.csv` are in the same folder.
3. Open the terminal.
4. Run:

```bash
python main.py
```

If you are using the Windows Python launcher:

```bash
py main.py
```

## Data Cleaning

The program performs the following cleaning operations:

1. Checks for missing values.
2. Fills missing numerical values using the median.
3. Fills missing categorical values using the mode.
4. Removes duplicate rows.

## Derived Column

The program creates a new column called `Average_Marks`.

It calculates the average of the first-period, second-period, and final grades.

```python
df["Average_Marks"] = df[["G1", "G2", "G3"]].mean(axis=1)
```

## Data Analysis Questions

### Question 1
What is the average final grade in each school?

Method: `groupby()`

### Question 2
What is the average mark for each study time group?

Method: `groupby()`

### Question 3
How many students passed in each school?

Condition: Final grade greater than or equal to 10.

Method: Filtering and `groupby()`

### Question 4
Which students have absences greater than the average?

Method: Filtering

### Question 5
What is the average final grade by gender?

Method: `groupby()`

## Output

The program displays:

- Original dataset
- Missing values
- Average final grade per school
- Average marks per study time
- Number of passed students per school
- Students with above-average absences
- Average final grade by gender

## Cleaned Dataset

After execution, the program creates:

`clean.csv`

This file contains the cleaned student records and the new `Average_Marks` column.

## Conclusion

This project demonstrates data loading, data cleaning, missing-value handling, derived-column creation, filtering, grouping, and CSV file export using Python and Pandas.
