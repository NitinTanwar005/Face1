import cv2
import os
import numpy as np
from tkinter import messagebox
import tkinter as tk

def train_classifier():
    # Dataset ka sahi path
    data_dir = r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\dataset"
    
    if not os.path.exists(data_dir):
        print("Dataset folder nahi mila!")
        return

    # Sirf images filtering taaki faltu files process na hon
    image_paths = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg','.webp'))]
    
    if len(image_paths) == 0:
        print("Dataset folder is empty plz capture photo.")
        return

    faces = []
    ids = []

    print(f"Total {len(image_paths)} photos not found. Training start...")

    for path in image_paths:
        try:
            # OpenCV se DIRECT image ko gray scale me read karenge (Fastest Method)
            gray_img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            
            # Image size ko thoda chhota karenge taaki training super-fast ho jaye
            gray_img = cv2.resize(gray_img, (200, 200))
            
            filename = os.path.split(path)[1]
            
            # ID nikalne ka sahi logic: student_name.ID.jpg format ke liye
            parts = filename.split('.')
            if len(parts) >= 3:
                # Agar file ka naam 'Nitin.1.jpg' hai toh parts[1] yani '1' ID banegi
                id_ = int(parts[1])
            else:
                # Agar standard format hai 'name.1.jpg' toh parts[-2] uthayega
                id_ = int(parts[-2])
                
            faces.append(gray_img)
            ids.append(id_)
        except Exception as e:
            print(f"Is photo me dikkat aayi {path}: {e}")

    # NumPy array me convert karna
    ids = np.array(ids, dtype=np.int32)
    faces = list(faces)

    try:
        # LBPH Recognizer create aur train karna
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.train(faces, ids)
        recognizer.write("classifier.yml")
        
        print("Training complete! 'classifier.yml' file ban gayi hai.")
        
        # Ek chhota alert popup dikhane ke liye
        root = tk.Tk()
        root.withdraw()
        messagebox.showinfo("Success", "Training completed successfully! Now you can start Attendance system .")
        root.destroy()
        
    except Exception as e:
        print(f"Training fail hui: {e}")

if __name__ == "__main__":
    train_classifier()