import os
import urllib.request

# Create a data directory if it doesn't exist
data_dir = "data"
os.makedirs(data_dir, exist_ok=True)

# Define the URLs and destination file paths
urls_and_paths = {
    "https://raw.githubusercontent.com/saiadityaus1/SparkCore1/master/usdata.csv": os.path.join(data_dir, "usdata.csv"),
    "https://raw.githubusercontent.com/saiadityaus1/SparkCore1/master/file1.txt": os.path.join(data_dir, "file1.txt"),
    "https://raw.githubusercontent.com/saiadityaus1/SparkCore1/master/file2.txt": os.path.join(data_dir, "file2.txt"),
    "https://raw.githubusercontent.com/saiadityaus1/SparkCore1/master/file3.txt": os.path.join(data_dir, "file3.txt"),
    "https://raw.githubusercontent.com/saiadityaus1/SparkCore1/master/file4.json": os.path.join(data_dir, "file4.json"),
    "https://raw.githubusercontent.com/saiadityaus1/SparkCore1/master/file5.parquet": os.path.join(data_dir, "file5.parquet"),
}

# Download each file
for url, path in urls_and_paths.items():
    urllib.request.urlretrieve(url, path)

print("Files downloaded successfully.")