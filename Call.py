import tkinter as tk
from LostTemple import start

widget = tk.Tk()
widget.title("Temple Game")
widget.geometry("500x400")

frame1 = tk.Frame(widget, bg="lightblue")
frame1.pack(fill="both", expand=True)

# Text widget to display the game
game_text = tk.Text(frame1)
game_text.pack(pady=10, padx=10,fill="both", expand=True)

# Button to start the game
btn1 = tk.Button(
    frame1,
    text="Start Game",
    command=lambda: start(game_text)
)
btn1.pack(pady=10)

widget.mainloop()