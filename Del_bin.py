import os
import zipfile
import tempfile
import shutil
from concurrent.futures import ThreadPoolExecutor
import time

start = time.time()

folder = os.path.dirname(os.path.abspath(__file__))
files_to_delete = {
    "file1.txt",
    "file2.txt",
    "file3.txt",
    "file4.txt",
    "file5.txt",
    "file6.txt",
    "file7.txt",
    "file8.txt",
    "file9.txt",
    "file10.txt",
    "file11.txt",
    "file12.txt",
    "file13.txt",
    "file14.txt",
    "file15.txt",
    "file16.txt"}


def clean_zip(zip_path):
    backup_path = zip_path.replace(".zip", "_backup.zip")
    shutil.copy2(zip_path, backup_path)
    print(f"🔹 Backup created: {os.path.basename(backup_path)}")

    temp_fd, temp_path = tempfile.mkstemp(suffix=".zip")
    os.close(temp_fd)

    with zipfile.ZipFile(zip_path, 'r') as zin, zipfile.ZipFile(temp_path, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            name = os.path.basename(item.filename)
            if name.lower().endswith('.bin') or name in files_to_delete:
                print(f"❌ Removed: {item.filename}")
                continue

            with zin.open(item.filename) as src, zout.open(item, 'w') as dst:
                shutil.copyfileobj(src, dst, length=1024 * 1024)

    shutil.move(temp_path, zip_path)
    print(f"✅ Cleaned: {os.path.basename(zip_path)}")

zip_files = [os.path.join(folder, f) for f in os.listdir(folder) if f.lower().endswith(".zip")]

with ThreadPoolExecutor(max_workers=4) as executor:  
    executor.map(clean_zip, zip_files)

print("🎉 Done! All ZIPs cleaned with backups.")
end = time.time() - start 
print(end) 