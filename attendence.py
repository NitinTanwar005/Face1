from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import simpledialog  
from PIL import Image, ImageTk
import mysql.connector
import cv2
import numpy as np
import os
import urllib.request
from datetime import datetime


class Attendance:
    def __init__(self, self_root):
        self.root = self_root
        self.root.geometry("1530x790+0+0")
        self.root.title("Attendance Marking System")
        
        title = Label(self.root, text="ATTENDANCE MARKING", font=("times new roman", 35, "bold"), bg="black", fg="white")
        title.place(x=0, y=0, width=1530, height=70)
        
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=0, y=70, width=1530, height=720)
        
        left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Attendance Options", font=("times new roman", 20, "bold"))
        left_frame.place(x=10, y=10, width=745, height=695)
        
        # Capture Photo Button
        Button(left_frame, text="Capture Student Photo", command=self.capture_photos, width=25, height=2, font=("times new roman", 16, "bold"), bg="purple", fg="white").pack(pady=15)
        
        Button(left_frame, text="Mark Attendance", command=self.mark_attendance, width=25, height=2, font=("times new roman", 16, "bold"), bg="blue", fg="white").pack(pady=15)
        Button(left_frame, text="View Attendance", command=self.view_attendance, width=25, height=2, font=("times new roman", 16, "bold"), bg="green", fg="white").pack(pady=15)
        Button(left_frame, text="Close", command=self.root.destroy, width=25, height=2, font=("times new roman", 16, "bold"), bg="red", fg="white").pack(pady=15)
        
        right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Attendance Details", font=("times new roman", 20, "bold"))
        right_frame.place(x=765, y=10, width=755, height=695)
        
        table_frame = Frame(right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=10, y=10, width=730, height=670)
        
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)
        
        self.attendance_table = ttk.Treeview(table_frame, columns=("ID", "Name", "Roll", "Time", "Date"), show="headings",
                                            xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.attendance_table.xview)
        scroll_y.config(command=self.attendance_table.yview)
        
        self.attendance_table.heading("ID", text="Student ID")
        self.attendance_table.heading("Name", text="Name")
        self.attendance_table.heading("Roll", text="Roll Number")
        self.attendance_table.heading("Time", text="Time")
        self.attendance_table.heading("Date", text="Date")
        
        self.attendance_table.column("ID", width=150)
        self.attendance_table.column("Name", width=200)
        self.attendance_table.column("Roll", width=150)
        self.attendance_table.column("Time", width=150)
        self.attendance_table.column("Date", width=150)
        
        self.attendance_table.pack(fill=BOTH, expand=1)
        
        self.fetch_attendance()
    
    def capture_photos(self):
        student_id = simpledialog.askstring("Input", "enter Student ID:", parent=self.root)
        
        if not student_id or student_id.strip() == "":
            messagebox.showwarning("Warning", "Student ID is imporatant to capture photo!", parent=self.root)
            return

        # 🛠️ Check if this Student ID actually exists in the database before capturing
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT Student_ID FROM student WHERE Student_ID=%s", (student_id,))
            result = my_cursor.fetchone()
            conn.close()
        except Exception as e:
            messagebox.showerror("Database Error", f"Database did not connect : {e}", parent=self.root)
            return

        if not result:
            messagebox.showerror("Error", f"Student ID {student_id} does not exist in database! Please add the student first.", parent=self.root)
            return

        if not os.path.exists("data"):
            os.makedirs("data")
            
        xml_filename = "haarcascade_frontalface_default.xml"
        if not os.path.exists(xml_filename):
            try:
                url = "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml"
                urllib.request.urlretrieve(url, xml_filename)
            except:
                pass

        face_cascade = cv2.CascadeClassifier(xml_filename)
        
        if face_cascade.empty():
            import cv2 as cv
            built_in_path = os.path.join(os.path.dirname(cv.__file__), 'data', xml_filename)
            face_cascade = cv2.CascadeClassifier(built_in_path)
            
        if face_cascade.empty():
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + xml_filename)

        if face_cascade.empty():
            messagebox.showerror("Error", "Face Detector XML file missing !", parent=self.root)
            return

        cap = cv2.VideoCapture(0)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        img_id = 0  
        messagebox.showinfo("Instructions", "As soon as the camera opens, photos will click very quickly. Move your face a little (different angles)!", parent=self.root)

        while True:
            ret, img = cap.read()
            if not ret:
                break
                
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)
            
            for (x, y, w, h) in faces:
                img_id += 1
                face_img_path = f"data/user.{student_id}.{img_id}.jpg"
                cv2.imwrite(face_img_path, gray[y:y+h, x:x+w])
                
                cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
                cv2.putText(img, f"Captured: {img_id}/100", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
                break  
            
            window_title = "Super Fast Photo Capture... Press ESC to Stop"
            cv2.imshow(window_title, img)
            
            # 🛠️ Break the loop if ESC is pressed OR the window's cross (X) button is clicked
            if cv2.waitKey(1) & 0xFF == 27 or img_id >= 100:
                break
            if cv2.getWindowProperty(window_title, cv2.WND_PROP_VISIBLE) < 1:
                break
                
        cap.release()
        cv2.destroyAllWindows()
        
        if img_id >= 100:
            messagebox.showinfo("Success", f"Dataset complete! 100 photos of Student ID {student_id} have been saved in the 'data' folder.", parent=self.root)
        else:
            messagebox.showwarning("Cancelled", f"Process has been stopped. Only {img_id} photos were saved.", parent=self.root)

    # ================== 🛠️ UPDATED & DEBUGGED MARK ATTENDANCE ==================
    def mark_attendance(self):
        xml_filename = "haarcascade_frontalface_default.xml"
        if not os.path.exists(xml_filename):
            try:
                url = "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml"
                urllib.request.urlretrieve(url, xml_filename)
            except:
                pass

        face_cascade = cv2.CascadeClassifier(xml_filename)
        
        if face_cascade.empty():
            import cv2 as cv
            built_in_path = os.path.join(os.path.dirname(cv.__file__), 'data', xml_filename)
            face_cascade = cv2.CascadeClassifier(built_in_path)
            
        if face_cascade.empty():
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + xml_filename)

        if face_cascade.empty():
            messagebox.showerror("Error", "Face Detector XML file missing hai!", parent=self.root)
            return

        cap = cv2.VideoCapture(0)
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        
        try:
            recognizer.read("classifier.yml")
        except:
            messagebox.showerror("Error", "Please train the data first (classifier.yml missing)", parent=self.root)
            cap.release()
            cv2.destroyAllWindows()
            return
        
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
        except Exception as e:
            messagebox.showerror("Database Error", f"Database did not connect : {e}", parent=self.root)
            cap.release()
            return
        
        font = cv2.FONT_HERSHEY_SIMPLEX
        id_present = set()
        
        while True:
            ret, img = cap.read()
            if not ret:
                break
            
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            
            for (x, y, w, h) in faces:
                id_, confidence = recognizer.predict(gray[y:y+h, x:x+w])
                
                # Round confidence value for displaying
                conf_val = round(100 - confidence)
                if conf_val < 0: conf_val = 0
                
                # 🛠️ DEBUG CHANGE: Agar score sahi hai (LBPH me confidence value jitni kam ho utna acha hota hai, isiliye original logic confidence < 60 ya < 70 check karta hai)
                # Humne is range ko thoda badha kar 75 tak kiya hai taaki matching asani se ho sake
                if confidence < 60:
                    my_cursor.execute("SELECT Name, Roll_No FROM student WHERE Student_ID=%s", (str(id_),))
                    result = my_cursor.fetchone()
                    
                    if result:
                        name, roll = result
                        # UI par Match % ya confidence dikhega taaki pata chale recognition kaam kar rhi hai ya nhi
                        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
                        cv2.putText(img, f"{name} ({conf_val}%)", (x, y-10), font, 0.8, (0, 255, 0), 2)
                        
                        if str(id_) not in id_present:
                            id_present.add(str(id_))
                            now = datetime.now()
                            time_str = now.strftime("%H:%M:%S")
                            date_str = now.strftime("%d/%m/%Y")
                            
                            try:
                                query = "INSERT INTO attendance (Student_ID, Name, Roll_No, Time, Date) VALUES (%s, %s, %s, %s, %s)"
                                my_cursor.execute(query, (str(id_), name, roll, time_str, date_str))
                                conn.commit()
                                print(f"Attendance marked successfully for ID: {id_}")
                            except Exception as e:
                                print(f"Error inserting attendance: {e}")
                    else:
                        # Agar classifier pehchan gya par database ke student table me woh ID hi nahi mili!
                        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 165, 0), 2)
                        cv2.putText(img, f"ID {id_} Not in DB", (x, y-10), font, 0.8, (255, 165, 0), 2)
                        print(f"Recognized ID {id_}, but this ID does not exist in 'student' table!")
                else:
                    # Agar confidence bohot kharab hai (Face match nahi hua)
                    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 2)
                    cv2.putText(img, f"Unknown ({conf_val}%)", (x, y-10), font, 0.8, (0, 0, 255), 2)
            
            window_title = "Attendance Marking Window"
            cv2.imshow(window_title, img)
            
            # 🛠️ Break the loop if ESC is pressed OR the window's cross (X) button is clicked
            if cv2.waitKey(1) & 0xFF == 27:
                break
            if cv2.getWindowProperty(window_title, cv2.WND_PROP_VISIBLE) < 1:
                break
        
        cap.release()
        cv2.destroyAllWindows()
        conn.close()
        self.fetch_attendance()
        messagebox.showinfo("Success", "Attendance process close ho gaya hai.", parent=self.root)
    
    def fetch_attendance(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT Student_ID, Name, Roll_No, Time, Date FROM attendance")
            data = my_cursor.fetchall()
            
            self.attendance_table.delete(*self.attendance_table.get_children())
            if len(data) != 0:
                for row in data:
                    self.attendance_table.insert("", END, values=row)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
    
    def view_attendance(self):
        self.fetch_attendance()


if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()