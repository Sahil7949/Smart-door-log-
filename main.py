import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
from PIL import Image, ImageTk 

# Always use the venv Python so cv2/pandas/sklearn are available
_script_dir = os.path.dirname(os.path.abspath(__file__))
_venv_python = os.path.join(_script_dir, 'venv', 'bin', 'python3')
PYTHON = _venv_python if os.path.exists(_venv_python) else sys.executable


def start_recognition():
    try:
        result = subprocess.run([PYTHON, 'test.py'], capture_output=True, text=True)
        if result.returncode != 0:
            messagebox.showerror("Error", f"Error in test.py:\n{result.stderr or result.stdout}")
        else:
            messagebox.showinfo("Success", "Attendance has been recorded.")
    except Exception as e:
        messagebox.showerror("Error", f"Error starting recognition: {str(e)}")
  
def search_log():
    try:
        subprocess.run([PYTHON, 'search.py']) 
    except Exception as e:
        messagebox.showerror("Error", f"Error running search: {str(e)}")

root = tk.Tk()
root.title("Smart Door Log")
root.geometry("900x700")

bg_image = Image.open("img.png")  
bg_image = bg_image.resize((900, 700))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)  

btn_style = {
    "font": ("Arial", 12, "bold"),
    "fg": "white",  
    "bg": "#121212", 
    "relief": "solid",  
    "borderwidth": 2,  
    "highlightthickness": 0, 
    "activebackground": "black",  
    "activeforeground": "white",  
    "cursor": "hand2" 
}

btn1 = tk.Button(root, text="Mark Your Attendance", command=start_recognition, **btn_style)
btn1.place(x=80, y=350, width=250, height=50)

btn2 = tk.Button(root, text="Search Log", command=search_log, **btn_style)
btn2.place(x=80, y=410, width=250, height=50)

root.mainloop()