import tkinter as tk

def show_frame(frame):
    frame.tkraise()  # Bring the selected frame to the front

root = tk.Tk()
root.title("tkraise() Example")
root.geometry("250x150")

# Configure root grid so frames expand
root.rowconfigure(0, weight=1)
root.columnconfigure(0, weight=1)

# Create two frames stacked in the same cell
frame1 = tk.Frame(root, bg="lightblue")
frame2 = tk.Frame(root, bg="lightgreen")
frame3 = tk.Frame(root, bg="lightyellow")

for frame in (frame1, frame2, frame3):
    frame.grid(row=0, column=0, sticky="nsew")  # Stack frames

# Frame 1 content (pack inside frame1 — allowed)
label1 = tk.Label(frame1, text="This is Frame 1", font=("Arial", 14))
label1.pack(pady=10, padx=20)
btn1 = tk.Button(frame1, text="Go to Frame 2", command=lambda: show_frame(frame2))
btn1.pack(side="left", pady=20, padx=20)
btn2 = tk.Button(frame1, text="Go to Frame 3", command=lambda: show_frame(frame3))
btn2.pack(side="left", pady=20, padx=20)

# Frame 2 content (pack inside frame2 — allowed)
label2 = tk.Label(frame2, text="This is Frame 2", font=("Arial", 14))
label2.pack( pady=10, padx=20)
btn3 = tk.Button(frame2, text="Go to Frame 1", command=lambda: show_frame(frame1))
btn3.pack(side="left", pady=20, padx=20)
btn4 = tk.Button(frame2, text="Go to Frame 3", command=lambda: show_frame(frame3))
btn4.pack(side="left", pady=20, padx=20)

label3 = tk.Label(frame3, text="This is Frame 3", font=("Arial", 14))
label3.pack(pady=10, padx=20)
btn5 = tk.Button(frame3, text="Go to Frame 1", command=lambda: show_frame(frame1))
btn5.pack(side="left", pady=20, padx=20)
btn6 = tk.Button(frame3, text="Go to Frame 2", command=lambda: show_frame(frame2))
btn6.pack(side="left", pady=20, padx=20)

# Show Frame 1 initially
show_frame(frame1)

root.mainloop()