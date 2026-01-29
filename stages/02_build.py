import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

input_path = "download/data.csv"
output_path = "brick/data.parquet"

def build_brick(input_path, output_path):
    print(f"Reading {input_path}...")
    df = pd.read_csv(input_path)
    
    # Check for SMILES column
    # The dataset is described as containing SMILES. Let's look for common names or just use the existing one.
    # Usually in Delaney dataset it is 'smiles' or 'SMILES'.
    
    print("Columns found:", df.columns.tolist())
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print(f"Writing to {output_path}...")
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_path)
    print(f"Build complete. {len(df)} records.")

if __name__ == "__main__":
    build_brick(input_path, output_path)
