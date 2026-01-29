import json
import os
import pandas as pd
import pyarrow.parquet as pq

def check_file(path):
    if not os.path.exists(path):
        print(f"MISSING: {path}")
        return False
    return True

def verify():
    print("Verifying brick...")
    
    # Check parquet
    if check_file("brick/data.parquet"):
        try:
            df = pd.read_parquet("brick/data.parquet")
            print(f"Parquet read success. Shape: {df.shape}")
            print(f"Columns: {df.columns.tolist()}")
        except Exception as e:
            print(f"Parquet read FAILED: {e}")
            return

    # Check metadata
    for f in [".bb/brick.jsonld", ".bb/provenance.jsonld", ".bb/datapackage.json"]:
        if check_file(f):
            try:
                with open(f) as je:
                    json.load(je)
                print(f"JSON valid: {f}")
            except Exception as e:
                print(f"JSON invalid {f}: {e}")

    # Check datapackage columns vs parquet
    try:
        with open(".bb/datapackage.json") as f:
            dp = json.load(f)
            dp_cols = [c['name'] for c in dp['tables'][0]['tableSchema']['columns']]
            pq_cols = df.columns.tolist()
            
            missing = set(dp_cols) - set(pq_cols)
            extra = set(pq_cols) - set(dp_cols)
            
            if missing:
                print(f"MISSING columns in parquet: {missing}")
            if extra:
                print(f"EXTRA columns in parquet: {extra}")
            if not missing and not extra:
                print("Columns match exactly.")
    except Exception as e:
        print(f"Datapackage check failed: {e}")

if __name__ == "__main__":
    verify()
