from tkinter import *
from tkinter import ttk
from tkinter import scrolledtext
import datetime


class ChatBot:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x600+300+100")
        self.root.title("ChatBot - Help Assistant")
        self.root.configure(bg="#2C3E50")
        
        title = Label(self.root, text="CHATBOT - HELP ASSISTANT", font=("times new roman", 25, "bold"), bg="black", fg="white")
        title.pack(fill=X)
        
        # Chat Frame
        chat_frame = Frame(self.root, bg="white")
        chat_frame.place(x=50, y=60, width=700, height=400)
        
        self.chat_display = scrolledtext.ScrolledText(chat_frame, wrap=WORD, bg="white", font=("Arial", 11))
        self.chat_display.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
        # Initial Message
        self.chat_display.insert(END, "🤖 Bot: Welcome! I'm your help assistant. Ask me anything about the Face Recognition System.\n\n")
        self.chat_display.insert(END, "Try asking:\n- How to add student?\n- How to mark attendance?\n- How to train data?\n\n")
        
        # Input Frame
        input_frame = Frame(self.root, bg="white")
        input_frame.place(x=50, y=470, width=700, height=60)
        
        self.input_entry = Entry(input_frame, font=("Arial", 12), bd=2, relief=RIDGE)
        self.input_entry.place(x=0, y=10, width=550, height=40)
        self.input_entry.bind("<Return>", lambda e: self.send_message())
        
        Button(input_frame, text="Send", command=self.send_message, width=10, font=("Arial", 12, "bold"), bg="blue", fg="white").place(x=560, y=10, height=40)
        
        # Clear Button
        Button(self.root, text="Clear Chat", command=self.clear_chat, width=15, font=("Arial", 12, "bold"), bg="red", fg="white").place(x=325, y=540)
        
        Button(self.root, text="Close", command=self.root.destroy, width=15, font=("Arial", 12, "bold"), bg="orange", fg="white").place(x=500, y=540)
    
    def send_message(self):
        user_input = self.input_entry.get()
        if user_input.strip() == "":
            return
        
        self.chat_display.insert(END, f"\n👤 You: {user_input}\n")
        
        response = self.get_response(user_input.lower())
        self.chat_display.insert(END, f"🤖 Bot: {response}\n\n")
        
        self.input_entry.delete(0, END)
        self.chat_display.yview(END)
    
    def get_response(self, text):
        responses = {
            "hello": "Hello! How can I help you today?",
            "hi": "Hi there! What would you like to know?",
            "how to add student": "To add a student: Go to Student Management → Fill all details → Click 'Save' → Select 'Take Photo Sample' → Click 'Take Photo Sample' button",
            "how to mark attendance": "To mark attendance: Go to Take Attendance → Click 'Mark Attendance' → Allow camera access → System will automatically detect and mark attendance",
            "how to train data": "To train data: Go to Train Photo Samples → Click 'Train Data Classifier' → Wait for completion message",
            "how to export attendance": "Go to Attendance Report → Click 'Export to Excel' or 'Export to CSV' → File will be saved in project folder",
            "what is face recognition": "Face Recognition is a biometric technology that identifies or verifies a person from a digital image or video frame",
            "algorithm used": "We use:\n1. Haarcascade (Object Detection)\n2. LBPH - Local Binary Patterns Histograms (Face Recognition)",
            "error": "If you're facing errors, please check:\n1. Camera is connected\n2. MySQL is running\n3. All libraries are installed",
            "thank": "You're welcome! Feel free to ask more questions.",
            "bye": "Goodbye! Have a great day!",
            "exit": "To exit: Click the 'Exit System' button on the home page",
            "developer": "This project is developed by NITIN, a Computer Science student from Hansi, Haryana"
        }
        
        for key in responses:
            if key in text:
                return responses[key]
        
        return "I'm not sure about that. Please try asking about: adding students, marking attendance, training data, or exporting reports."
    
    def clear_chat(self):
        self.chat_display.delete(1.0, END)
        self.chat_display.insert(END, "🤖 Bot: Chat cleared. Ask me anything!\n\n")


if __name__ == "__main__":
    root = Tk()
    obj = ChatBot(root)
    root.mainloop()