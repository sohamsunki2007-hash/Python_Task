import os
import shutil

source = input("Enter source folder path: ")

destination = os.path.join(source, "JPG_Images")

if not os.path.isdir(source):
    print("Source folder does not exist!")

else:
    os.makedirs(destination, exist_ok=True)

    count = 0

    for file in os.listdir(source):

        if file.lower().endswith(".jpg"):

            source_path = os.path.join(source, file)
            destination_path = os.path.join(destination, file)

            if os.path.isfile(source_path):

                if not os.path.exists(destination_path):
                    shutil.move(source_path, destination_path)
                    count += 1
                    print("Moved:", file)
                else:
                    print("Skipped existing file:", file)

    print("Total images moved:", count)