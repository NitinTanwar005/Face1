from tkinter import *
from tkinter import ttk


class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x600+300+100")
        self.root.title("Developer Information")
        self.root.configure(bg="#2C3E50")
        
        title = Label(self.root, text="DEVELOPER INFORMATION", font=("times new roman", 25, "bold"), bg="black", fg="white")
        title.pack(fill=X)
        
        main_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        main_frame.place(x=0, y=50, width=800, height=550)
        
        Label(main_frame, text="Face Recognition Attendance System", font=("times new roman", 20, "bold"), bg="white", fg="#2C3E50").pack(pady=20)
        Label(main_frame, text="Developed by:", font=("times new roman", 16, "bold"), bg="white", fg="grey").pack(pady=10)
        Label(main_frame, text="NITIN", font=("times new roman", 22, "bold"), bg="white", fg="blue").pack(pady=5)
        Label(main_frame, text="Computer Science Student", font=("times new roman", 14), bg="white").pack(pady=5)
        Label(main_frame, text="Mahendergarh, Haryana, India", font=("times new roman", 14), bg="white").pack(pady=5)
        Label(main_frame, text="Project Year: 2026", font=("times new roman", 14), bg="white").pack(pady=5)
        Label(main_frame, text="Email: nitintanwar9937", font=("times new roman", 12), bg="white", fg="grey").pack(pady=5)
        Label(main_frame, text="Instagram: @nitin._.tanwar_", font=("times new roman", 12), bg="white", fg="grey").pack(pady=5)
        
        Button(main_frame, text="Close", command=self.root.destroy, width=15, font=("times new roman", 14, "bold"), bg="red", fg="white").pack(pady=30)


if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()