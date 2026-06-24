import os
import shutil

folder_path = input("Enter the folder path: ")

quotations = ['"', "'"]
if folder_path[0] in quotations and folder_path[-1] in quotations:
    folder_path = folder_path[1:-1]

for item_name in os.listdir(folder_path):
    item_path = os.path.join(folder_path, item_name)

    if os.path.isdir(item_path):   #Checks if it is a folder , and skip if its a folder (directory)
        continue

    #Else, its a file, so we will move it to a folder based on its extension

    name_part, ext = os.path.splitext(item_name) 
    ext = ext.lower().lstrip(".")

    if ext:
        folder_name = ext
    else:
        folder_name = "unclassified"

    dest_folder = os.path.join(folder_path, folder_name)

    if not os.path.exists(dest_folder):
        os.makedirs(dest_folder)

    dest_path = os.path.join(dest_folder, item_name)

    if os.path.exists(dest_path):
        answer = input("{} already exists in {}/. Overwrite? [y/n]: ".format(item_name, folder_name))
        if answer.strip().lower() != "y":
            print("Kept old file: {}".format(item_name))
            continue

    shutil.move(item_path, dest_path)
    print("Moved: {}  ->  {}/".format(item_name, folder_name))