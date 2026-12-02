import pandas as pd
import sys

def validate_data(file_path):
    print(f"Running DataOps Pipeline: Validating {file_path}...")
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print("❌ Error: Data file not found.")
        sys.exit(1)
        
    # 1. Check for missing values
    if df.isnull().sum().sum() > 0:
        print("❌ Data Validation Failed: Missing values found.")
        sys.exit(1)
        
    # 2. Check for expected feature count (40 features + label + attack_type = 42)
    if len(df.columns) != 42: 
        print(f"❌ Data Validation Failed: Expected 42 columns, got {len(df.columns)}.")
        sys.exit(1)
        
    print("✅ Data Validation Passed! Data is clean and ready.")

if __name__ == "__main__":
    # We will validate the training data you downloaded from Colab
    validate_data("data/processed/reduced_train.csv")