from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector

class Login:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Login - Face Recognition System")
        self.root.configure(bg="#2C3E50")
        
        # Frame
        frame = Frame(self.root, bg="white")
        frame.place(x=500, y=150, width=550, height=500)
        
        # Title
        title = Label(frame, text="FACE RECOGNITION SYSTEM", font=("times new roman", 25, "bold"), bg="white", fg="#2C3E50")
        title.place(x=50, y=30)
        
        subtitle = Label(frame, text="Login Here", font=("times new roman", 15, "bold"), bg="white", fg="#2C3E50")
        subtitle.place(x=200, y=80)
        
        # Username
        lbl_user = Label(frame, text="Username", font=("times new roman", 14, "bold"), bg="white", fg="grey")
        lbl_user.place(x=50, y=150)
        
        self.txt_user = Entry(frame, font=("times new roman", 14), bg="lightgray")
        self.txt_user.place(x=50, y=180, width=450, height=35)
        
        # Password
        lbl_pass = Label(frame, text="Password", font=("times new roman", 14, "bold"), bg="white", fg="grey")
        lbl_pass.place(x=50, y=230)
        
        self.txt_pass = Entry(frame, font=("times new roman", 14), bg="lightgray", show="*")
        self.txt_pass.place(x=50, y=260, width=450, height=35)
        
        # Login Button
        btn_login = Button(frame, text="Login", command=self.login_function, font=("times new roman", 16, "bold"), bg="#2C3E50", fg="white", cursor="hand2")
        btn_login.place(x=50, y=330, width=450, height=40)
        
        # Register Button
        btn_register = Button(frame, text="Register New User", command=self.register_function, font=("times new roman", 14), bg="white", fg="#2C3E50", cursor="hand2", bd=0)
        btn_register.place(x=180, y=390)
        
        # Background Image
        try:
            img = Image.open(r"C:\Users\Nitin\Downloads\Telegram Desktop\face\images\login_bg.jpg")
            img = img.resize((1530, 790), Image.Resampling.LANCZOS)
            self.photoimg = ImageTk.PhotoImage(img)
            bg_lbl = Label(self.root, image=self.photoimg)
            bg_lbl.place(x=0, y=0, width=1530, height=790)
        except:
            pass
    
    def login_function(self):
        if self.txt_user.get() == "" or self.txt_pass.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Nitin", database="face1")
                my_cursor = conn.cursor()
                my_cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (self.txt_user.get(), self.txt_pass.get()))
                row = my_cursor.fetchone()
                
                if row is None:
                    messagebox.showerror("Error", "Invalid Username or Password", parent=self.root)
                else:
                    messagebox.showinfo("Success", "Login Successful", parent=self.root)
                    self.root.destroy()
                    from face import Face
                    root = Tk()
                    obj = Face(root)
                    root.mainloop()
                
                conn.close()
            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
    
    def register_function(self):
        self.root.destroy()
        from register import Register
        root = Tk()
        obj = Register(root)
        root.mainloop()


if __name__ == "__main__":
    root = Tk()
    obj = Login(root)
    root.mainloop()