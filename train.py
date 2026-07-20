import cv2
import os
import numpy as np
from PIL import Image
from tkinter import messagebox

def train_classifier():
    # Aapke dataset folder ka path
    data_dir = r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\dataset"
    
    if not os.path.exists(data_dir):
        messagebox.showerror("Error", f"Dataset folder nahi mila: {data_dir}")
        return

    path = [os.path.join(data_dir, f) for f in os.listdir(data_dir)]
    faces = []
    ids = []

    for image in path:
        # Check karein ki file .jpg ya .png hai ya nahi
        if os.path.splitext(image)[1].lower() in ['.jpg', '.jpeg', '.png','.webp']:
            try:
                img = Image.open(image).convert('L')  # Gray scale mein convert
                image_np = np.array(img, 'uint8')
                
                # File name se ID nikalna (Jaise Nitid.1.jpg me se ID extract karna)
                # Agar aapne ID numeric rakhi hai toh yeh use integer me badal dega
                filename = os.path.split(image)[1]
                # Naming format ke hisab se id extract karein (e.g., student.1.jpg)
                parts = filename.split('.')
                if len(parts) >= 2:
                    try:
                        id_ = int(parts[1])
                        faces.append(image_np)
                        ids.append(id_)
                    except ValueError:
                        # Agar naam me id numerical nahi hai toh temporary id assign hogi
                        pass
            except Exception as e:
                print(f"Error processing image {image}: {e}")

    ids = np.array(ids)

    # Train the classifier and save
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.train(faces, ids)
        recognizer.write("classifier.yml")
        messagebox.showinfo("Success", "Training completed successfully! 'classifier.yml' file created sucessfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Training fail ho gayi: {e}\n\nKripya check karein ki opencv-contrib-python install hai ya nahi.")

if __name__ == "__main__":
    train_classifier()