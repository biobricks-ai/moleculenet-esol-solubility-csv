import requests
import os

url = "http://deepchem.io.s3-website-us-west-1.amazonaws.com/datasets/delaney-processed.csv"
output_path = "download/data.csv"

def download_file(url, output_path):
    print(f"Downloading {url} to {output_path}...")
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(output_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print("Download complete.")
    else:
        raise Exception(f"Failed to download file: Status code {response.status_code}")

if __name__ == "__main__":
    download_file(url, output_path)
