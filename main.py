import shutil, os

versions = "versions"
os.makedirs(versions, exist_ok=True)

file = input("File: ")

if os.path.exists(file):
    count = len(os.listdir(versions))
    shutil.copy(file, f"{versions}/v{count}_{file}")
    print("Saved version")
