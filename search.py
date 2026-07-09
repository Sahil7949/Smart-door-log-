import tkinter as tk
from tkinter import messagebox, ttk
import pandas as pd
import os

class SearchGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Search Attendance")
        self.root.geometry("700x500")
        self.root.configure(bg="#1e2a38")
        self.root.resizable(False, False)

        # Force light style for Entry using ttk
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Custom.TEntry",
                        fieldbackground="white",
                        foreground="#1e2a38",
                        background="white",
                        padding=10,
                        font=("Arial", 15))

        # Title
        tk.Label(
            root, text="Search Attendance",
            font=("Arial", 22, "bold"), bg="#1e2a38", fg="#ffffff"
        ).pack(pady=(50, 5))

        # Subtitle
        tk.Label(
            root, text="Find who has marked attendance today",
            font=("Arial", 11), bg="#1e2a38", fg="#7f9ab0"
        ).pack(pady=(0, 30))

        # Label
        tk.Label(
            root, text="Enter Name",
            font=("Arial", 13, "bold"), bg="#1e2a38", fg="#a8c0d6"
        ).pack(anchor="center")

        # Outer frame = blue border
        border_frame = tk.Frame(root, bg="#2980b9", bd=0)
        border_frame.pack(pady=10, ipadx=2, ipady=2)

        # Inner white frame = background of entry
        inner_frame = tk.Frame(border_frame, bg="white", bd=0)
        inner_frame.pack(padx=2, pady=2)

        # Entry inside the white frame
        self.entry_name = tk.Entry(
            inner_frame,
            width=34,
            font=("Arial", 15),
            bg="white",
            fg="#1e2a38",
            insertbackground="#1e2a38",
            relief="flat",
            bd=6,
            highlightthickness=0
        )
        self.entry_name.pack()
        self.entry_name.focus()

        # Search button
        tk.Button(
            root, text="  Search  ",
            command=self.search_name,
            font=("Arial", 13, "bold"),
            bg="#2980b9", fg="white",
            activebackground="#1f6fa0",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=20, pady=10,
            bd=0
        ).pack(pady=20)

    def search_name(self):
        name = self.entry_name.get().strip().title()
        if not name:
            messagebox.showwarning("Input Error", "Please enter a name to search.")
            return

        file_path = f'Attendance/Attendance_{pd.Timestamp.today().strftime("%d-%m-%Y")}.csv'

        if not os.path.exists(file_path):
            messagebox.showerror("File Not Found", f"Attendance file for today not found:\n{file_path}")
            return

        try:
            df = pd.read_csv(file_path)
            if "NAME" not in df.columns or "TIME" not in df.columns:
                messagebox.showerror("Error", "CSV file does not contain required columns: 'NAME' and 'TIME'")
                return
            df['NAME'] = df['NAME'].astype(str).str.title()
            result_df = df[df['NAME'] == name]
            if not result_df.empty:
                result = "\n".join([f"{row['NAME']} - {row['TIME']}" for _, row in result_df.iterrows()])
            else:
                result = "No records found."
        except Exception as e:
            result = f"Error reading file: {str(e)}"

        messagebox.showinfo("Search Result", result)

if __name__ == "__main__":
    root = tk.Tk()
    app = SearchGUI(root)
    root.mainloop()