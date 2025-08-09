import tkinter as tk

class Interface:
    def __init__():
        self.root = tk.Tk(className="Weather App")
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x_coordinate = (screen_width // 2) - (500 // 2)
        y_coordinate = (screen_height // 2) - (500 // 2)
        self.root.geometry(f"500x500+{x_coordinate}+{y_coordinate}")

    def run():
        self.root.mainloop()
        