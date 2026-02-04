import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox
from PIL import Image, ImageDraw

#Config
CANVAS_WIDTH = 800
CANVAS_HEIGHT = 600
DEFAULT_COLOR = "white"
DEFAULT_BRUSH_SIZE = 5
BG_COLOR = "#1e1e1e"


class PaintApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Draw!")
        self.root.configure(bg=BG_COLOR)
        self.brush_color = DEFAULT_COLOR
        self.brush_size = DEFAULT_BRUSH_SIZE
        self.drawing = False
        self.last_x = 0
        self.last_y = 0

        #PIL image
        self.image = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), "#000000")
        self.draw = ImageDraw.Draw(self.image)

        self.create_ui()

    #UI
    def create_ui(self):
        
        top_frame = tk.Frame(self.root, bg=BG_COLOR)
        top_frame.pack(fill="x", pady=6)

        tk.Button(
            top_frame,
            text="Color",
            command=self.choose_color,
            bg="#333333",
            fg="white",
            width=10,
        ).pack(side="left", padx=5)

        tk.Button(
            top_frame,
            text="Brush +",
            command=lambda: self.change_brush(2),
            bg="#333333",
            fg="white",
            width=10,
        ).pack(side="left", padx=5)

        tk.Button(
            top_frame,
            text="Brush -",
            command=lambda: self.change_brush(-2),
            bg="#333333",
            fg="white",
            width=10,
        ).pack(side="left", padx=5)

        tk.Button(
            top_frame,
            text="Clear",
            command=self.clear_canvas,
            bg="#333333",
            fg="white",
            width=10,
        ).pack(side="left", padx=5)

        tk.Button(
            top_frame,
            text="Save",
            command=self.save_image, 
            bg="#333333",
            fg="white",
            width=10,
        ).pack(side="left", padx=5)

        #Brush size label
        self.brush_label = tk.Label(
            top_frame,
            text=f"Brush size: {self.brush_size}",
            fg="white",
            bg=BG_COLOR,
            font=("Segoe UI", 10),
        )
        self.brush_label.pack(side="right", padx=10)

        #Canvas
        self.canvas = tk.Canvas(
            self.root,
            bg="black",
            width=CANVAS_WIDTH,
            height=CANVAS_HEIGHT,
            cursor="cross",
        )
        self.canvas.pack(padx=10, pady=10)

        #Bind mouse events
        self.canvas.bind("<ButtonPress-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw_motion)
        self.canvas.bind("<ButtonRelease-1>", self.stop_draw)

    #Brush and color
    def choose_color(self):
        color = colorchooser.askcolor(color=self.brush_color)[1]
        if color:
            self.brush_color = color

    def change_brush(self, delta):
        self.brush_size = max(1, self.brush_size + delta)
        self.brush_label.config(text=f"Brush size: {self.brush_size}")

    #For drawing
    def start_draw(self, event):
        self.drawing = True
        self.last_x = event.x
        self.last_y = event.y

    def draw_motion(self, event):
        if not self.drawing:
            return
        x, y = event.x, event.y
        self.canvas.create_line(
            self.last_x,
            self.last_y,
            x,
            y,
            fill=self.brush_color,
            width=self.brush_size,
            capstyle=tk.ROUND,
            smooth=True,
        )
        #Draw the same thing on PIL image
        self.draw.line(
            [self.last_x, self.last_y, x, y],
            fill=self.brush_color,
            width=self.brush_size,
        )
        self.last_x = x
        self.last_y = y

    def stop_draw(self, event):
        self.drawing = False

    #For actions
    def clear_canvas(self):
        if messagebox.askyesno("Clear Canvas", "Are you sure you want to clear?"):
            self.canvas.delete("all")
            self.image = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), "#000000")
            self.draw = ImageDraw.Draw(self.image)

    def save_image(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png")],
            title="Save Image",
        )
        if file_path:
            try:
                self.image.save(file_path)
                messagebox.showinfo("Saved", f"Image saved to {file_path}")
            except Exception as e:
                messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    PaintApp(root)
    root.mainloop()

