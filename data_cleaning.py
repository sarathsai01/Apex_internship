import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import openpyxl
import os

def main():
    print("--- ApexPlanet Internship Task 1: Data Wrangling ---")
    
    # Ensure all files are read and saved in the same folder as the script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, "superstore.csv")
    
    try:
        df = pd.read_csv(file_path, encoding="ISO-8859-1")
        print("Dataset loaded successfully.")
    except FileNotFoundError:
        print(f"Error: 'superstore.csv' not found at {file_path}. Please ensure the file is in the same directory as this script.")
        return
        
    original_rows, original_cols = df.shape
    
    print("\n--- 2. Dataset Overview ---")
    print(f"Dataset Shape: {original_rows} rows, {original_cols} columns")
    print("\nDataset Info:")
    df.info()
    print("\nData Types:")
    print(df.dtypes)
    print("\nMissing Values:")
    print(df.isnull().sum())
    
    duplicates = df.duplicated().sum()
    print(f"\nDuplicate Records: {duplicates}")
    
    print("\n--- 3. Handling Missing Values ---")
    initial_missing = df.isnull().sum().sum()
    
    for col in df.columns:
        if df[col].dtype in ['int64', 'float64']:
            df[col] = df[col].fillna(df[col].median())
        else:
            mode_val = df[col].mode()
            if not mode_val.empty:
                df[col] = df[col].fillna(mode_val[0])
            else:
                df[col] = df[col].fillna('Unknown')
            
    print("Missing values handled.")
            
    print("\n--- 4. Removing Duplicates ---")
    df.drop_duplicates(inplace=True)
    print(f"Removed {duplicates} duplicate rows.")
    
    print("\n--- 5. Standardizing Column Names ---")
    df.columns = df.columns.str.lower().str.replace(' ', '_').str.replace('-', '_')
    print("Column names standardized.")
    
    print("\n--- 6. Converting Dates ---")
    date_cols = [col for col in df.columns if 'date' in col]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce')
        print(f"Converted '{col}' to datetime format.")
        
    print("\n--- 7. Detecting Outliers ---")
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
        if not outliers.empty:
            print(f"Found {len(outliers)} outliers in '{col}'")
            
    print("\n--- 8. Creating Visualizations ---")
    
    plt.figure(figsize=(10, 6))
    sns.heatmap(df.isnull(), cbar=False, cmap='viridis')
    plt.title("Missing Values Heatmap (Post-Cleaning)")
    plt.tight_layout()
    plt.savefig(os.path.join(script_dir, 'missing_values_heatmap.png'))
    plt.close()
    
    if 'sales' in df.columns:
        plt.figure(figsize=(10, 6))
        sns.histplot(df['sales'], bins=50, kde=True, color='blue')
        plt.title('Sales Distribution')
        plt.tight_layout()
        plt.savefig(os.path.join(script_dir, 'sales_distribution.png'))
        plt.close()
        
    if 'profit' in df.columns:
        plt.figure(figsize=(10, 6))
        sns.histplot(df['profit'], bins=50, kde=True, color='green')
        plt.title('Profit Distribution')
        plt.tight_layout()
        plt.savefig(os.path.join(script_dir, 'profit_distribution.png'))
        plt.close()
        
    plt.figure(figsize=(10, 8))
    correlation_matrix = df[numeric_cols].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.savefig(os.path.join(script_dir, 'correlation_heatmap.png'))
    plt.close()
    
    if 'sales' in df.columns and 'profit' in df.columns:
        plt.figure(figsize=(12, 6))
        
        plt.subplot(1, 2, 1)
        sns.boxplot(y=df['sales'], color='lightblue')
        plt.title('Sales Boxplot')
        
        plt.subplot(1, 2, 2)
        sns.boxplot(y=df['profit'], color='lightgreen')
        plt.title('Profit Boxplot')
        
        plt.tight_layout()
        plt.savefig(os.path.join(script_dir, 'outlier_boxplots.png'))
        plt.close()
        
    print(f"Visualizations saved as PNG files in {script_dir}.")

    print("\n--- 9. Feature Engineering ---")
    created_columns = []
    
    if 'order_date' in df.columns:
        df['order_year'] = df['order_date'].dt.year
        df['order_month'] = df['order_date'].dt.month
        created_columns.extend(['order_year', 'order_month'])
        
    if 'profit' in df.columns and 'sales' in df.columns:
        df['profit_margin'] = np.where(df['sales'] > 0, df['profit'] / df['sales'], 0)
        created_columns.append('profit_margin')
        
    print(f"Created new features: {', '.join(created_columns)}")
        
    print("\n--- 10. Exporting Cleaned Data ---")
    cleaned_filename = os.path.join(script_dir, "cleaned_superstore.csv")
    df.to_csv(cleaned_filename, index=False)
    print(f"Saved cleaned dataset to 'cleaned_superstore.csv'")
    
    print("\n--- 11. Creating Data Dictionary ---")
    data_dict = pd.DataFrame({
        'Column Name': df.columns,
        'Data Type': df.dtypes.astype(str),
        'Non-Null Count': df.notnull().sum(),
        'Example Value': df.iloc[0].astype(str) if not df.empty else ""
    })
    
    dict_filename = os.path.join(script_dir, "data_dictionary.xlsx")
    data_dict.to_excel(dict_filename, index=False)
    print(f"Saved data dictionary to 'data_dictionary.xlsx'")
    
    print("\n==========================================")
    print("             FINAL SUMMARY                ")
    print("==========================================")
    print(f"Original rows:         {original_rows}")
    print(f"Final rows:            {df.shape[0]}")
    print(f"Missing values handled:{initial_missing}")
    print(f"Duplicates removed:    {duplicates}")
    print(f"New columns created:   {', '.join(created_columns) if created_columns else 'None'}")
    print("==========================================")
    
if __name__ == "__main__":
    main()
