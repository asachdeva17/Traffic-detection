import tkinter as tk
from tkinter import filedialog, messagebox
from trafficdetection import video_count

selected_path = ""

def choose_file():
    global selected_path
    path = filedialog.askopenfilename(
        title="Choose a traffic video",
        filetypes=[("Video files", "*.mp4 *.avi *.mov"), ("All files", "*.*")]
    )
    if path:
        selected_path = path
        file_label.config(text=path)

window = tk.Tk()
window.title("Traffic Congestion Detector")
window.geometry("600x400")

tk.Label(window, text="Traffic Congestion Detector", font=("Arial", 16, "bold")).pack(pady=10)

tk.Button(window, text="Choose video", command=choose_file).pack(pady=5)
file_label = tk.Label(window, text="No file selected")
file_label.pack(pady=5)

window.mainloop()