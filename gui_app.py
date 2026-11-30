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

def start_analysis():
    if not selected_path:
        messagebox.showerror("No video", "Please choose a video first.")
        return

    try:
        interval = int(interval_entry.get())
    except ValueError:
        messagebox.showerror("Invalid interval", "Please enter a whole number.")
        return
    if interval <= 0:
        messagebox.showerror("Invalid interval", "The interval must be greater than 0.")
        return

    results_box.delete("1.0", tk.END)
    results_box.insert(tk.END, "Analysing... press q in the video window to stop early.\n")
    window.update()

    report = video_count(selected_path, interval)

    results_box.delete("1.0", tk.END)
    if report is None:
        messagebox.showerror("Error", "Could not open the video.")
        return
    if not report.intervals:
        results_box.insert(tk.END, "No results. The video may be too short.\n")
        return

    for r in report.intervals:
        results_box.insert(tk.END, f"{r.start_time:.0f}s to {r.end_time:.0f}s: average {r.average_count:.1f}, {r.level}\n")
    results_box.insert(tk.END, "\nOverall: " + report.overall_level())

window = tk.Tk()
window.title("Traffic Congestion Detector")
window.geometry("600x400")

tk.Label(window, text="Traffic Congestion Detector", font=("Arial", 16, "bold")).pack(pady=10)

tk.Button(window, text="Choose video", command=choose_file).pack(pady=5)
file_label = tk.Label(window, text="No file selected")
file_label.pack(pady=5)

tk.Label(window, text="Interval in seconds:").pack()
interval_entry = tk.Entry(window, width=10)
interval_entry.insert(0, "10")
interval_entry.pack(pady=5)

tk.Button(window, text="Start analysis", command=start_analysis).pack(pady=10)

results_box = tk.Text(window, height=10, width=60)
results_box.pack(pady=5)

window.mainloop()