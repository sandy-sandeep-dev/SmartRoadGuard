import os

labels_folder = "data/road_damage_dataset"

folders = ["train", "valid", "test"]

for folder in folders:
    label_path = os.path.join(labels_folder, folder, "labels")

    for file in os.listdir(label_path):
        file_path = os.path.join(label_path, file)

        with open(file_path, "r") as f:
            lines = f.readlines()

        new_lines = []
        for line in lines:
            parts = line.split()
            parts[0] = "1"  # convert class to speedbreaker
            new_lines.append(" ".join(parts) + "\n")

        with open(file_path, "w") as f:
            f.writelines(new_lines)

print("All speedbreaker labels converted to class 1 successfully!")