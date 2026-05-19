# ApexPlanet Internship Task 1: Data Wrangling

## Objective
The objective of this project is to perform end-to-end data wrangling on the `superstore.csv` dataset. This involves data cleaning, handling missing values, standardizing formats, detecting outliers, creating visualizations, and performing basic feature engineering. 

## Tools Used
- **Python**: Primary programming language.
- **pandas**: Data manipulation and analysis.
- **numpy**: Numerical operations.
- **matplotlib** & **seaborn**: Data visualization.
- **openpyxl**: Exporting data dictionaries to Excel format.

## Steps Performed
1. **Loaded the Dataset**: Imported the `superstore.csv` dataset using pandas.
2. **Exploratory Data Analysis (EDA)**: Displayed dataset shape, info, data types, and initial missing/duplicate values.
3. **Missing Value Imputation**: Handled numerical missing values using the median and categorical missing values using the mode.
4. **Duplicate Removal**: Identified and removed duplicate records to ensure data integrity.
5. **Column Standardization**: Standardized column names by converting them to lowercase and replacing spaces and dashes with underscores.
6. **Date Conversion**: Automatically detected date columns and converted them to `datetime` objects.
7. **Outlier Detection**: Used the Interquartile Range (IQR) method to detect and report outliers in numerical columns.
8. **Visualizations**: Generated multiple charts (Missing Values Heatmap, Sales/Profit Distributions, Correlation Heatmap, Boxplots) to visualize distributions and relationships.
9. **Feature Engineering**: Created useful new columns such as `order_year`, `order_month`, and `profit_margin`.
10. **Data Export**: Exported the final processed dataset to `cleaned_superstore.csv`.
11. **Data Dictionary**: Automatically generated a `data_dictionary.xlsx` containing column metadata and types.

## Output Files
- `data_cleaning.py`: The complete Python script performing all data wrangling operations.
- `cleaned_superstore.csv`: The final cleaned and transformed dataset (generated after running the script).
- `data_dictionary.xlsx`: A summary file mapping dataset columns to their respective data types and properties (generated after running the script).
- `*.png`: Various visualization files (e.g., `correlation_heatmap.png`, `sales_distribution.png` - generated after running the script).

## Conclusion
This script provides a robust, easy-to-understand, and beginner-friendly workflow for standardizing, cleaning, and preparing raw datasets for further analysis or machine learning tasks. It successfully transforms the Superstore dataset into an easily interpretable, analysis-ready format.
