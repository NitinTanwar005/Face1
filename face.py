from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from student import Detail
from train_data import TrainData
from attendence import Attendance
from devloper import Developer
from chatbot import ChatBot
import os


class Face:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition Attendance System")
        self.root.configure(bg="#2C3E50")

        # Background
        try:
            img = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\images\OIP.jpg")
            img = img.resize((1530, 790), Image.Resampling.LANCZOS)
            self.photoimg = ImageTk.PhotoImage(img)
            f_lbl = Label(self.root, image=self.photoimg)
            f_lbl.place(x=0, y=0, width=1530, height=790)
        except:
            f_lbl = Frame(self.root, bg="#2C3E50")
            f_lbl.place(x=0, y=0, width=1530, height=790)

        # Title
        title_lbl = Label(f_lbl, text="FACE RECOGNITION ATTENDANCE SYSTEM", 
                         font=("times new roman", 35, "bold"), bg="black", fg="white")
        title_lbl.place(x=0, y=0, width=1530, height=70)


        # Button 1 - Student Management
        img1 = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\images\detail.jpg")
        img1 = img1.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        b1 = Button(f_lbl, command=self.student_details, image=self.photoimg1, cursor="hand2", relief=RIDGE)
        b1.place(x=200, y=100, width=220, height=220)

        b1_1 = Button(f_lbl, text="Student Management", command=self.student_details, 
                     cursor="hand2", font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=200, y=320, width=220, height=40)

        # Button 2 - Face Detection
        img2 = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\images\face.jpg")
        img2 = img2.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        b2 = Button(f_lbl, command=self.face_detector, image=self.photoimg2, cursor="hand2", relief=RIDGE)
        b2.place(x=500, y=100, width=220, height=220)

        b2_1 = Button(f_lbl, text="Face Detection", command=self.face_detector, 
                     cursor="hand2", font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b2_1.place(x=500, y=320, width=220, height=40)

        # Button 3 - Attendance
        img3 = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\images\attendance.jpg")
        img3 = img3.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        b3 = Button(f_lbl, command=self.attendance_data, image=self.photoimg3, cursor="hand2", relief=RIDGE)
        b3.place(x=800, y=100, width=220, height=220)

        b3_1 = Button(f_lbl, text="Take Attendance", command=self.attendance_data, 
                     cursor="hand2", font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b3_1.place(x=800, y=320, width=220, height=40)

        # Button 4 - ChatBot
        img4 = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\images\help.jpg")
        img4 = img4.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b4 = Button(f_lbl, command=self.chatbot, image=self.photoimg4, cursor="hand2", relief=RIDGE)
        b4.place(x=1100, y=100, width=220, height=220)

        b4_1 = Button(f_lbl, text="ChatBot", command=self.chatbot, 
                     cursor="hand2", font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b4_1.place(x=1100, y=320, width=220, height=40)

        # Button 5 - Train Data
        img5 = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\images\train.jpg")
        img5 = img5.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b5 = Button(f_lbl, command=self.train_data, image=self.photoimg5, cursor="hand2", relief=RIDGE)
        b5.place(x=200, y=380, width=220, height=220)

        b5_1 = Button(f_lbl, text="Train Photo Samples", command=self.train_data, 
                     cursor="hand2", font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b5_1.place(x=200, y=600, width=220, height=40)

        # Button 6 - Attendance Report
        img6 = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\images\photo.jpg")
        img6 = img6.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b6 = Button(f_lbl, command=self.attendance_report, image=self.photoimg6, cursor="hand2", relief=RIDGE)
        b6.place(x=500, y=380, width=220, height=220)

        b6_1 = Button(f_lbl, text="Attendance Report", command=self.attendance_report, 
                     cursor="hand2", font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b6_1.place(x=500, y=600, width=220, height=40)

        # Button 7 - Developer
        img7 = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\images\devlop.jpg")
        img7 = img7.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b7 = Button(f_lbl, command=self.developer, image=self.photoimg7, cursor="hand2", relief=RIDGE)
        b7.place(x=800, y=380, width=220, height=220)

        b7_1 = Button(f_lbl, text="Developer", command=self.developer, 
                     cursor="hand2", font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b7_1.place(x=800, y=600, width=220, height=40)

        # Button 8 - Exit
        img8 = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\images\exit.jpg")
        img8 = img8.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b8 = Button(f_lbl, command=self.exit, image=self.photoimg8, cursor="hand2", relief=RIDGE)
        b8.place(x=1100, y=380, width=220, height=220)

        b8_1 = Button(f_lbl, text="Exit System", command=self.exit, 
                     cursor="hand2", font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b8_1.place(x=1100, y=600, width=220, height=40)

    # Function Buttons
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Detail(self.new_window)

    def face_detector(self):
        self.new_window = Toplevel(self.root)
        self.app = FaceDetector(self.new_window)

    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = TrainData(self.new_window)

    def attendance_report(self):
        self.new_window = Toplevel(self.root)
        self.app = AttendanceReport(self.new_window)

    def developer(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)

    def chatbot(self):
        self.new_window = Toplevel(self.root)
        self.app = ChatBot(self.new_window)

    def exit(self):
        self.root.destroy()


class FaceDetector:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x650+300+100")
        self.root.title("Face Detection")
        
        # State variables to handle camera loop cleanly
        self.cap = None
        self.is_camera_on = False
        
        title = Label(self.root, text="FACE DETECTION", font=("times new roman", 25, "bold"), bg="black", fg="white")
        title.pack(fill=X)
        
        btn_frame = Frame(self.root, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=50, width=800, height=60)
        
        # Fixed layout using pack inside the frame so buttons don't get clipped or cut off
        self.btn_open = Button(btn_frame, text="Open Camera", command=self.open_camera, width=20, font=("times new roman", 14, "bold"), bg="blue", fg="white")
        self.btn_open.pack(side=LEFT, padx=50, pady=5)
        
        btn_close = Button(btn_frame, text="Close", command=self.close_window, width=20, font=("times new roman", 14, "bold"), bg="red", fg="white")
        btn_close.pack(side=RIGHT, padx=50, pady=5)
        
        self.video_canvas = Label(self.root, bg="black")
        self.video_canvas.place(x=0, y=110, width=800, height=540)
        
        # Handle manual window close ('X' button) safely
        self.root.protocol("WM_DELETE_WINDOW", self.close_window)
    
    def open_camera(self):
        if self.is_camera_on:
            return # Prevent opening multiple camera instances
            
        import cv2
        from PIL import Image, ImageTk
        
        self.cap = cv2.VideoCapture(0)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.is_camera_on = True
        self.btn_open.config(state=DISABLED) # Disable button while running
        
        def update_frame():
            if not self.is_camera_on or self.cap is None:
                return
                
            ret, frame = self.cap.read()
            if ret:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_cascade.detectMultiScale(gray, 1.3, 5)
                
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                    cv2.putText(frame, "Face Detected", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
                
                # Resize the camera frame dynamically to fit the 800x540 black canvas window perfectly
                frame = cv2.resize(frame, (800, 540))
                img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(img)
                imgtk = ImageTk.PhotoImage(image=img)
                
                self.video_canvas.imgtk = imgtk
                self.video_canvas.configure(image=imgtk)
            
            if self.is_camera_on:
                self.root.after(10, update_frame)
        
        update_frame()
        
    def close_window(self):
        import cv2
        self.is_camera_on = False
        if self.cap is not None:
            self.cap.release()
        cv2.destroyAllWindows()
        self.root.destroy()


class AttendanceReport:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Attendance Report")
        
        title = Label(self.root, text="ATTENDANCE REPORT", font=("times new roman", 35, "bold"), bg="black", fg="white")
        title.place(x=0, y=0, width=1530, height=70)
        
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=0, y=70, width=1530, height=720)
        
        left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Options", font=("times new roman", 20, "bold"))
        left_frame.place(x=10, y=10, width=300, height=695)
        
        Button(left_frame, text="Export to Excel", command=self.export_excel, width=25, height=2, font=("times new roman", 14, "bold"), bg="green", fg="white").pack(pady=20)
        Button(left_frame, text="Export to CSV", command=self.export_csv, width=25, height=2, font=("times new roman", 14, "bold"), bg="blue", fg="white").pack(pady=20)
        Button(left_frame, text="Refresh", command=self.fetch_attendance, width=25, height=2, font=("times new roman", 14, "bold"), bg="orange", fg="white").pack(pady=20)
        Button(left_frame, text="Close", command=self.root.destroy, width=25, height=2, font=("times new roman", 14, "bold"), bg="red", fg="white").pack(pady=20)
        
        right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Attendance Details", font=("times new roman", 20, "bold"))
        right_frame.place(x=320, y=10, width=1200, height=695)
        
        table_frame = Frame(right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=10, y=10, width=1175, height=670)
        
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
        self.attendance_table.column("Name", width=250)
        self.attendance_table.column("Roll", width=150)
        self.attendance_table.column("Time", width=150)
        self.attendance_table.column("Date", width=150)
        
        self.attendance_table.pack(fill=BOTH, expand=1)
        
        self.fetch_attendance()
    
    def fetch_attendance(self):
        import mysql.connector
        from tkinter import ttk 
        from tkinter import messagebox
        
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT Student_ID, Name, Roll_No, Time, Date FROM attendance")
            data = my_cursor.fetchall()
            
            if len(data) != 0:
                self.attendance_table.delete(*self.attendance_table.get_children())
                for row in data:
                    self.attendance_table.insert("", END, values=row)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
    
    def export_excel(self):
        import mysql.connector
        import openpyxl
        from tkinter import messagebox
        from datetime import datetime
        
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT Student_ID, Name, Roll_No, Time, Date FROM attendance")
            data = my_cursor.fetchall()
            conn.close()
            
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Attendance"
            
            ws.append(["Student ID", "Name", "Roll Number", "Time", "Date"])
            for row in data:
                ws.append(row)
            
            filename = f"Attendance_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            wb.save(filename)
            messagebox.showinfo("Success", f"Excel file saved as {filename}", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
    
    def export_csv(self):
        import mysql.connector
        import csv
        from tkinter import messagebox
        from datetime import datetime
        
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT Student_ID, Name, Roll_No, Time, Date FROM attendance")
            data = my_cursor.fetchall()
            conn.close()
            
            filename = f"Attendance_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["Student ID", "Name", "Roll Number", "Time", "Date"])
                writer.writerows(data)
            
            messagebox.showinfo("Success", f"CSV file saved as {filename}", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Face(root)
    root.mainloop()