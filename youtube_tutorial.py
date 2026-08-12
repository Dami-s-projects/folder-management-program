import os, shutil

folder = input("Folder path: ").strip('"\'')
groups = {"jpg": "Images", "jpeg": "Images", "png": "Images",
          "mp4": "Videos", "mov": "Videos",
          "mp3": "Audio", "wav": "Audio",
          "pdf": "Documents", "docx": "Documents", "txt": "Documents"}

for item in os.listdir(folder):
    if os.path.isfile(os.path.join(folder, item)):
        ext = item.split(".")[-1].lower()
        dest = os.path.join(folder, groups.get(ext, "Other"))
        os.makedirs(dest, exist_ok=True)
        shutil.move(os.path.join(folder, item), dest)
