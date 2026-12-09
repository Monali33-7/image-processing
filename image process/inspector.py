import os
import cv2

folder_path = "C:\\Users\\Abcom\\Desktop\\mailman\\image process"

total = 0
corrupt = 0

for file in os.listdir(folder_path):
    if file.lower().endswith(('.jpg', '.png', '.jpeg', '.webp')):
        total += 1
        path = os.path.join(folder_path, file)
        img = cv2.imread(path)
        
        if img is None:
            print(f"CORRUPT: {file}")
            corrupt += 1
        else:
            h, w, _ = img.shape
            print(f"{file} - {w}x{h}")

print(f"\nTotal: {total} | Good: {total-corrupt} | Corrupt: {corrupt}")