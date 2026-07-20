from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import mysql.connector

class Register:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Register - Face Recognition System")
        self.root.configure(bg="#2C3E50")
        
        # Frame
        frame = Frame(self.root, bg="white")
        frame.place(x=500, y=100, width=550, height=600)
        
        title = Label(frame, text="REGISTER HERE", font=("times new roman", 20, "bold"), bg="white", fg="#2C3E50")
        title.place(x=150, y=30)
        
        # Username
        Label(frame, text="Username", font=("times new roman", 14, "bold"), bg="white", fg="grey").place(x=50, y=100)
        self.txt_user = Entry(frame, font=("times new roman", 14), bg="lightgray")
        self.txt_user.place(x=50, y=130, width=450, height=35)
        # Email
        Label(frame, text="Email", font=("times new roman", 14, "bold"), bg="white", fg="grey").place(x=50, y=180)
        self.txt_email = Entry(frame, font=("times new roman", 14), bg="lightgray")
        self.txt_email.place(x=50, y=210, width=450, height=35)
        # Password
        Label(frame, text="Password", font=("times new roman", 14, "bold"), bg="white", fg="grey").place(x=50, y=260)
        self.txt_pass = Entry(frame, font=("times new roman", 14), bg="lightgray", show="*")
        self.txt_pass.place(x=50, y=290, width=450, height=35)
        # Confirm Password
        Label(frame, text="Confirm Password", font=("times new roman", 14, "bold"), bg="white", fg="grey").place(x=50, y=340)
        self.txt_conf_pass = Entry(frame, font=("times new roman", 14), bg="lightgray", show="*")
        self.txt_conf_pass.place(x=50, y=370, width=450, height=35)
        # Register Button
        Button(frame, text="Register", command=self.register_function, font=("times new roman", 16, "bold"), bg="#2C3E50", fg="white", cursor="hand2").place(x=50, y=430, width=450, height=40)
        # Back to Login
        Button(frame, text="Back to Login", command=self.back_to_login, font=("times new roman", 14), bg="white", fg="#2C3E50", cursor="hand2", bd=0).place(x=200, y=490)
    
    def register_function(self):
        if self.txt_user.get() == "" or self.txt_pass.get() == "" or self.txt_conf_pass.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        elif self.txt_pass.get() != self.txt_conf_pass.get():
            messagebox.showerror("Error", "Password and Confirm Password should be same", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
                my_cursor = conn.cursor()
                my_cursor.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)", 
                                (self.txt_user.get(), self.txt_email.get(), self.txt_pass.get()))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Registration Successful", parent=self.root)
                self.back_to_login()
            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
    
    def back_to_login(self):
        self.root.destroy()
        from login import Login
        root = Tk()
        obj = Login(root)
        root.mainloop()

if __name__ == "__main__":
    root = Tk()
    obj = Register(root)
    root.mainloop()