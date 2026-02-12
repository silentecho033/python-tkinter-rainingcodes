import tkinter as tk
import random

# --- Setup window ---
root = tk.Tk()
root.title("Matrix Rain")
root.configure(bg="black")
root.geometry("800x600")

# --- Canvas ---
canvas = tk.Canvas(root, width=800, height=600, bg="black")
canvas.pack()

# --- Settings ---
characters = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()"
columns = 80
font_size = 15
speed_range = (2, 8)  # Pixels per frame for each column
drops = []

# Initialize drops
for i in range(columns):
    drop = {
        "x": i * font_size,
        "y": random.randint(-600, 0),
        "speed": random.randint(*speed_range)
    }
    drops.append(drop)

# --- Draw function ---
def draw_rain():
    canvas.delete("all")  # Clear canvas each frame

    for drop in drops:
        trail_length = 10
        # Draw trail
        for j in range(trail_length):
            y = drop["y"] - j * font_size
            if y < 0:
                continue
            # Fading green for trail
            green_value = max(0, 255 - j * 20)
            color = f"#{0:02x}{green_value:02x}{0:02x}"
            char = random.choice(characters)
            canvas.create_text(drop["x"], y, text=char, fill=color, font=("Courier", font_size))

        # Glowing white head
        head_char = random.choice(characters)
        canvas.create_text(drop["x"], drop["y"], text=head_char, fill="white", font=("Courier", font_size))

        # Move drop down
        drop["y"] += drop["speed"]
        if drop["y"] > 600:
            drop["y"] = random.randint(-50, 0)
            drop["speed"] = random.randint(*speed_range)

    root.after(50, draw_rain)

draw_rain()
root.mainloop()
