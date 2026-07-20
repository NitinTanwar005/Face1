from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
import cv2
import os
import numpy as np
import urllib.request  # 🌐 Network download ke liye uri import


class Detail:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System - Student Details")

        # Variables
        self.var_dep = StringVar()
        self.var_course = StringVar() 
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_std_roll = StringVar()
        self.var_std_div = StringVar()
        self.var_std_gender = StringVar()
        self.var_std_email = StringVar()  
        self.var_std_phone = StringVar()
        self.var_std_address = StringVar()
        self.var_radio1 = StringVar()
        
        # Background Image
        try:
            img = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\images\std.jpg")
            img = img.resize((1530, 790), Image.Resampling.LANCZOS)
            self.photo = ImageTk.PhotoImage(img)
            f_lbl = Label(self.root, image=self.photo)
            f_lbl.place(x=0, y=0, width=1530, height=790)
        except:
            f_lbl = Frame(self.root, bg="#f0f2f5")
            f_lbl.place(x=0, y=0, width=1530, height=790)

        # Title
        title_lbl = Label(f_lbl, text="STUDENT DETAILS", font=("times new roman", 35, "bold"), bg="white", fg="black")
        title_lbl.place(x=0, y=0, width=1530, height=50)

        # Main Frame
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=0, y=60, width=1530, height=720)

        # Left Frame
        left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, 
                               text="Student Management", font=("times new roman", 20, "bold"))
        left_frame.place(x=10, y=10, width=745, height=695)

        # Current Details Frame
        current_frame = LabelFrame(left_frame, bd=2, bg="white", relief=RIDGE, 
                                  text="Current Details", font=("times new roman", 16, "bold"))
        current_frame.place(x=10, y=5, width=720, height=135)
         
        # Department
        dep_label = Label(current_frame, text="Department", font=("times new roman", 13, "bold"), bg="white")
        dep_label.grid(row=0, column=0, padx=10, pady=8, sticky=W)
        dep_combo = ttk.Combobox(current_frame, textvariable=self.var_dep, font=("times new roman", 12), 
                                state="readonly", width=16)
        dep_combo["values"] = ("Select Department", "Computer", "IT", "Civil", "Mechanical", 
                              "Electrical", "Electronics", "BCA", "BBA", "MBA")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=5, pady=8, sticky=W)

        # Course
        course_label = Label(current_frame, text="Course", font=("times new roman", 13, "bold"), bg="white")
        course_label.grid(row=0, column=2, padx=15, pady=8, sticky=W)
        course_combo = ttk.Combobox(current_frame, textvariable=self.var_course, 
                                    font=("times new roman", 12), state="readonly", width=16)
        course_combo["values"] = ("Select Course", "Cyber Security", "PHP", "Java", "Python")
        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=5, pady=8, sticky=W)
        
        # Year
        year_label = Label(current_frame, text="Year", font=("times new roman", 13, "bold"), bg="white")
        year_label.grid(row=1, column=0, padx=10, pady=8, sticky=W) 
        year_combo = ttk.Combobox(current_frame, textvariable=self.var_year, 
                                  font=("times new roman", 12), state="readonly", width=16)
        year_combo["values"] = ("Select Year", "2020-21", "2021-22", "2022-23", "2023-24", 
                               "2024-25", "2025-26", "2026-27", "2027-28", "2028-29", "2029-30")
        year_combo.current(0) 
        year_combo.grid(row=1, column=1, padx=5, pady=8, sticky=W)
        
        # Semester
        semester_label = Label(current_frame, text="Semester", font=("times new roman", 13, "bold"), bg="white")   
        semester_label.grid(row=1, column=2, padx=15, pady=8, sticky=W)
        semester_combo = ttk.Combobox(current_frame, textvariable=self.var_semester, 
                                      font=("times new roman", 12), state="readonly", width=16)
        semester_combo["values"] = ("Select Semester", "1", "2", "3", "4", "5", "6", "7", "8")
        semester_combo.current(0)
        semester_combo.grid(row=1, column=3, padx=5, pady=8, sticky=W)
        
        # Student Information Frame
        std_frame = LabelFrame(left_frame, bd=2, bg="white", relief=RIDGE, 
                              text="Student Information", font=("times new roman", 16, "bold"))
        std_frame.place(x=10, y=145, width=720, height=515)

        # Row 0
        Label(std_frame, text="Student ID:", font=("times new roman", 12, "bold"), bg="white").grid(row=0, column=0, padx=10, pady=8, sticky=W)
        ttk.Entry(std_frame, textvariable=self.var_std_id, width=17, font=("times new roman", 12)).grid(row=0, column=1, padx=5, pady=8, ipady=2, sticky=W)     
        
        Label(std_frame, text="Student Name:", font=("times new roman", 12, "bold"), bg="white").grid(row=0, column=2, padx=15, pady=8, sticky=W)
        ttk.Entry(std_frame, textvariable=self.var_std_name, width=17, font=("times new roman", 12)).grid(row=0, column=3, padx=5, pady=8, ipady=2, sticky=W)      

        # Row 1
        Label(std_frame, text="Roll Number:", font=("times new roman", 12, "bold"), bg="white").grid(row=1, column=0, padx=10, pady=8, sticky=W)
        ttk.Entry(std_frame, textvariable=self.var_std_roll, width=17, font=("times new roman", 12)).grid(row=1, column=1, padx=5, pady=8, ipady=2, sticky=W)  

        Label(std_frame, text="Class Div:", font=("times new roman", 12, "bold"), bg="white").grid(row=1, column=2, padx=15, pady=8, sticky=W)
        ttk.Entry(std_frame, textvariable=self.var_std_div, width=17, font=("times new roman", 12)).grid(row=1, column=3, padx=5, pady=8, ipady=2, sticky=W)

        # Row 2
        Label(std_frame, text="Gender:", font=("times new roman", 12, "bold"), bg="white").grid(row=2, column=0, padx=10, pady=8, sticky=W)    
        ttk.Entry(std_frame, textvariable=self.var_std_gender, width=17, font=("times new roman", 12)).grid(row=2, column=1, padx=5, pady=8, ipady=2, sticky=W)  

        Label(std_frame, text="Email:", font=("times new roman", 12, "bold"), bg="white").grid(row=2, column=2, padx=15, pady=8, sticky=W)
        ttk.Entry(std_frame, textvariable=self.var_std_email, width=17, font=("times new roman", 12)).grid(row=2, column=3, padx=5, pady=8, ipady=2, sticky=W)

        # Row 3
        Label(std_frame, text="Phone Number:", font=("times new roman", 12, "bold"), bg="white").grid(row=3, column=0, padx=10, pady=8, sticky=W)
        ttk.Entry(std_frame, textvariable=self.var_std_phone, width=17, font=("times new roman", 12)).grid(row=3, column=1, padx=5, pady=8, ipady=2, sticky=W)

        Label(std_frame, text="Address:", font=("times new roman", 12, "bold"), bg="white").grid(row=3, column=2, padx=15, pady=8, sticky=W)
        ttk.Entry(std_frame, textvariable=self.var_std_address, width=17, font=("times new roman", 12)).grid(row=3, column=3, padx=5, pady=8, ipady=2, sticky=W)

        # Row 4 (Radio buttons)
        ttk.Radiobutton(std_frame, variable=self.var_radio1, text="Take Photo Sample", value="Yes").grid(row=4, column=0, columnspan=2, padx=10, pady=12, sticky=W)
        ttk.Radiobutton(std_frame, variable=self.var_radio1, text="No Photo Sample", value="No").grid(row=4, column=2, columnspan=2, padx=15, pady=12, sticky=W)

        # Button Frame
        button_frame = Frame(std_frame, bg="white")
        button_frame.grid(row=5, column=0, columnspan=4, padx=5, pady=5, sticky=W)

        Button(button_frame, text="Save", command=self.data_fetch, width=13, font=("times new roman", 11, "bold"), bg="blue", fg="white").grid(row=0, column=0, padx=4, pady=5)
        Button(button_frame, text="Update", command=self.update_data, width=13, font=("times new roman", 11, "bold"), bg="blue", fg="white").grid(row=0, column=1, padx=4, pady=5)
        Button(button_frame, text="Delete", command=self.delete_data, width=13, font=("times new roman", 11, "bold"), bg="blue", fg="white").grid(row=0, column=2, padx=4, pady=5)
        Button(button_frame, text="Reset", command=self.reset_fields, width=13, font=("times new roman", 11, "bold"), bg="blue", fg="white").grid(row=0, column=3, padx=4, pady=5)  

        Button(button_frame, text="Take Photo Sample", command=self.generate_dataset, width=28, font=("times new roman", 11, "bold"), bg="blue", fg="white").grid(row=1, column=0, columnspan=2, padx=4, pady=5)
        Button(button_frame, text="Update Photo Sample", command=self.generate_dataset, width=28, font=("times new roman", 11, "bold"), bg="blue", fg="white").grid(row=1, column=2, columnspan=2, padx=4, pady=5)

        # Right Frame
        right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, 
                                text="Student Details View", font=("times new roman", 20, "bold"))
        right_frame.place(x=765, y=10, width=755, height=695)

        # Search Frame
        search_frame = LabelFrame(right_frame, bd=2, bg="white", relief=RIDGE, 
                                  text="Search Details", font=("times new roman", 16, "bold"))
        search_frame.place(x=10, y=5, width=730, height=135)
        
        Label(search_frame, text="Search By:", font=("times new roman", 13, "bold"), bg="white").grid(row=0, column=0, padx=10, pady=15, sticky=W)   
        
        self.var_search = StringVar()
        self.var_search_text = StringVar()
        
        search_combo = ttk.Combobox(search_frame, textvariable=self.var_search, font=("times new roman", 12), state="readonly", width=14)
        search_combo["values"] = ("Select Option", "Roll Number", "Name", "Phone Number", "Email")
        search_combo.grid(row=0, column=1, padx=5, pady=15, sticky=W)
        search_combo.current(0) 

        ttk.Entry(search_frame, textvariable=self.var_search_text, width=15, font=("times new roman", 12)).grid(row=0, column=2, padx=5, pady=15, ipady=2, sticky=W) 

        Button(search_frame, text="Search", command=self.search_data, width=12, font=("times new roman", 11, "bold"), bg="blue", fg="white").grid(row=0, column=3, padx=5, pady=15) 
        Button(search_frame, text="Show All", command=self.fetch_data, width=12, font=("times new roman", 11, "bold"), bg="blue", fg="white").grid(row=0, column=4, padx=5, pady=15)

        # Table Frame
        table_frame = Frame(right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=10, y=145, width=730, height=515)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL) 
        
        self.student_table = ttk.Treeview(table_frame, columns=("Dep", "Course", "Year", "Semester", "Student_ID", "Name", 
                    "Roll_No", "Div", "Gender", "Email", "Phone", "Address"), show="headings",
            xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y) 
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)   

        self.student_table.heading("Dep", text="Department")
        self.student_table.heading("Course", text="Course")
        self.student_table.heading("Year", text="Year")
        self.student_table.heading("Semester", text="Semester")
        self.student_table.heading("Student_ID", text="Student ID")
        self.student_table.heading("Name", text="Name")
        self.student_table.heading("Roll_No", text="Roll Number")
        self.student_table.heading("Div", text="Class Div")
        self.student_table.heading("Gender", text="Gender")
        self.student_table.heading("Email", text="Email")
        self.student_table.heading("Phone", text="Phone")
        self.student_table.heading("Address", text="Address")
        
        self.student_table.column("Dep", width=100)
        self.student_table.column("Course", width=100)
        self.student_table.column("Year", width=80)
        self.student_table.column("Semester", width=80)
        self.student_table.column("Student_ID", width=100)
        self.student_table.column("Name", width=150)
        self.student_table.column("Roll_No", width=100)
        self.student_table.column("Div", width=80)
        self.student_table.column("Gender", width=80)
        self.student_table.column("Email", width=150)
        self.student_table.column("Phone", width=100)
        self.student_table.column("Address", width=200)
        
        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        
        self.fetch_data()

    def _validate_fields(self):
        if (self.var_dep.get() == "Select Department" or self.var_course.get() == "Select Course" or
            self.var_year.get() == "Select Year" or self.var_semester.get() == "Select Semester" or
            self.var_std_id.get().strip() == "" or self.var_std_name.get().strip() == ""):
            return False
        return True

    def reset_fields(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_std_roll.set("")
        self.var_std_div.set("")
        self.var_std_gender.set("")
        self.var_std_email.set("")
        self.var_std_phone.set("")
        self.var_std_address.set("")
        self.var_radio1.set("")

    def data_fetch(self):
        if not self._validate_fields():
            messagebox.showerror("Error", "All Fields are Required", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            query = ("INSERT INTO student (`Dep`, `Course`, `Year`, `Semester`, `Student_ID`, `Name`, `Roll_No`, `Div`, `Gender`, `Email`, `Phone`, `Address`) "
                     "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)")
            values = (self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_semester.get(),
                     self.var_std_id.get(), self.var_std_name.get(), self.var_std_roll.get(), self.var_std_div.get(),
                     self.var_std_gender.get(), self.var_std_email.get(), self.var_std_phone.get(), self.var_std_address.get())
            my_cursor.execute(query, values)
            conn.commit()
            conn.close()
            self.fetch_data()
            self.reset_fields()
            messagebox.showinfo("Success", "Data saved successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

    def update_data(self):
        if not self._validate_fields():
            messagebox.showerror("Error", "All Fields are Required", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            query = ("UPDATE student SET `Dep`=%s, `Course`=%s, `Year`=%s, `Semester`=%s, `Name`=%s, `Roll_No`=%s, "
                     "`Div`=%s, `Gender`=%s, `Email`=%s, `Phone`=%s, `Address`=%s WHERE `Student_ID`=%s")
            values = (self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_semester.get(),
                     self.var_std_name.get(), self.var_std_roll.get(), self.var_std_div.get(),
                     self.var_std_gender.get(), self.var_std_email.get(), self.var_std_phone.get(),
                     self.var_std_address.get(), self.var_std_id.get())
            my_cursor.execute(query, values)
            conn.commit()
            affected = my_cursor.rowcount
            conn.close()
            if affected == 0:
                messagebox.showinfo("Info", "No record found to update", parent=self.root)
            else:
                self.fetch_data()
                self.reset_fields()
                messagebox.showinfo("Success", "Data updated successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

    def delete_data(self):
        if self.var_std_id.get().strip() == "":
            messagebox.showerror("Error", "Student ID is required for delete", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            query = "DELETE FROM student WHERE `Student_ID`=%s"
            my_cursor.execute(query, (self.var_std_id.get(),))
            conn.commit()
            affected = my_cursor.rowcount
            conn.close()
            if affected == 0:
                messagebox.showinfo("Info", "No record found to delete", parent=self.root)
            else:
                self.fetch_data()
                self.reset_fields()
                messagebox.showinfo("Success", "Data deleted successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

    def search_data(self):
        if self.var_search.get() == "Select Option" or self.var_search_text.get() == "":
            messagebox.showerror("Error", "Please select search option and enter search text", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            search_map = {"Roll Number": "Roll_No", "Name": "Name", "Phone Number": "Phone", "Email": "Email"}
            column = search_map.get(self.var_search.get())
            query = f"SELECT `Dep`, `Course`, `Year`, `Semester`, `Student_ID`, `Name`, `Roll_No`, `Div`, `Gender`, `Email`, `Phone`, `Address` FROM student WHERE `{column}` LIKE %s"
            my_cursor.execute(query, ('%' + self.var_search_text.get() + '%',))
            data = my_cursor.fetchall()
            if len(data) != 0:
                self.student_table.delete(*self.student_table.get_children())
                for row in data:
                    self.student_table.insert("", END, values=row)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

    def fetch_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT `Dep`, `Course`, `Year`, `Semester`, `Student_ID`, `Name`, `Roll_No`, `Div`, `Gender`, `Email`, `Phone`, `Address` FROM student")
            data = my_cursor.fetchall()
            if len(data) != 0:
                self.student_table.delete(*self.student_table.get_children())
                for row in data:
                    self.student_table.insert("", END, values=row)
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_focus = self.student_table.focus()
        content = self.student_table.item(cursor_focus)
        data = content["values"]
        if data and len(data) == 12:
            self.var_dep.set(data[0])
            self.var_course.set(data[1])
            self.var_year.set(data[2])
            self.var_semester.set(data[3])
            self.var_std_id.set(data[4])
            self.var_std_name.set(data[5])
            self.var_std_roll.set(data[6])
            self.var_std_div.set(data[7])
            self.var_std_gender.set(data[8])
            self.var_std_email.set(data[9])
            self.var_std_phone.set(data[10])
            self.var_std_address.set(data[11])

    def generate_dataset(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error", "Student ID is required", parent=self.root)
            return
        if self.var_radio1.get() != "Yes":
            messagebox.showerror("Error", "Please select 'Take Photo Sample' option", parent=self.root)
            return
        
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT `Name` FROM student WHERE `Student_ID`=%s", (self.var_std_id.get(),))
            result = my_cursor.fetchone()
            conn.close()
            
            if result is None:
                messagebox.showerror("Error", "Student ID not found in database", parent=self.root)
                return
            
            student_name = result[0]
            self.mark_attendance(student_name)
            messagebox.showinfo("Success", "Dataset generated successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

    # 🛠️ GLOBAL ONLINE FIX: Yeh ab direct online repository se XML load kar lega agar computer me nahi mili toh.
    def mark_attendance(self, student_name):
        xml_filename = 'haarcascade_frontalface_default.xml'
        
        # Agar local computer me file nahi milti toh online link se chupchaap download karega
        if not os.path.exists(xml_filename):
            try:
                url = "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml"
                urllib.request.urlretrieve(url, xml_filename)
            except Exception as e:
                pass

        face_cascade = cv2.CascadeClassifier(xml_filename)
        
        # Fallback agar file empty reh jaye
        if face_cascade.empty():
            import cv2 as cv
            built_in_path = os.path.join(os.path.dirname(cv.__file__), 'data', xml_filename)
            face_cascade = cv2.CascadeClassifier(built_in_path)
            
        if face_cascade.empty():
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + xml_filename)
            
        cap = cv2.VideoCapture(0)
        sample_num = 0
        
        while True:
            ret, img = cap.read()
            if not ret:
                break
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            if face_cascade.empty():
                messagebox.showerror("Classifier Error", "XML file download fail ho gayi aur local system me bhi nahi hai. Internet on karke check karein.", parent=self.root)
                break
                
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            for (x, y, w, h) in faces:
                sample_num += 1
                if not os.path.exists(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\dataset"):
                    os.makedirs(r"C:\Users\Nitin\Downloads\Telegram Desktop\face1\dataset")
                cv2.imwrite(f"C:\\Users\\Nitin\\Downloads\\Telegram Desktop\\face1\\dataset\\{student_name}.{sample_num}.jpg", gray[y:y+h, x:x+w])
                cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
                cv2.putText(img, f"Sample: {sample_num}", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
            
            cv2.imshow("Capture Face", img)
            if cv2.waitKey(100) & 0xFF == 27 or sample_num >= 100:
                break
        
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    obj = Detail(root)
    root.mainloop()