from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import cv2
import os
import numpy as np


class TrainData:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x600+300+100")
        self.root.title("Train Data Classifier")
        
        title = Label(self.root, text="TRAIN DATA CLASSIFIER", font=("times new roman", 25, "bold"), bg="black", fg="white")
        title.pack(fill=X)
        
        main_frame = Frame(self.root, bd=2, relief=RIDGE)
        main_frame.place(x=0, y=50, width=800, height=550)
        
        Button(main_frame, text="Train Data Classifier", command=self.train_classifier, width=30, height=3, font=("times new roman", 16, "bold"), bg="blue", fg="white").pack(pady=50)
        Button(main_frame, text="Close", command=self.root.destroy, width=30, height=3, font=("times new roman", 16, "bold"), bg="red", fg="white").pack(pady=20)
        
        self.status_label = Label(main_frame, text="", font=("times new roman", 12))
        self.status_label.pack(pady=20)
    
    def train_classifier(self):
        data_path = r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\dataset"
        
        if not os.path.exists(data_path):
            messagebox.showerror("Error", "Dataset folder not found. Please add student photos first.", parent=self.root)
            return
        
        images = []
        ids = []
        
        for file_name in os.listdir(data_path):
            if file_name.endswith(".jpg") or file_name.endswith(".png"):
                img_path = os.path.join(data_path, file_name)
                img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
                
                # Extract student ID from filename (e.g., "John.1.jpg" -> ID extracted from database)
                # For simplicity, we'll use the filename pattern: StudentName.ID.jpg
                try:
                    id_ = int(os.path.basename(file_name).split('.')[1])
                    images.append(img)
                    ids.append(id_)
                except:
                    continue
        
        if len(images) == 0:
            messagebox.showerror("Error", "No images found in dataset", parent=self.root)
            return
        
        ids = np.array(ids)
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.train(images, ids)
        recognizer.save(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\classifier.yml")
        
        self.status_label.config(text="Training completed successfully!", fg="green")
        messagebox.showinfo("Success", "Data classifier trained successfully", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = TrainData(root)
    root.mainloop()