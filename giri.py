import tkinter as tk
import math

class HandRotatingInterface:
    def __init__(self, root):
        self.root = root
        self.root.title("Girigo Hand Interface")
        self.root.geometry("400x450")
        self.root.configure(bg="#1e1e24")

        self.center_x = 200
        self.center_y = 220
        self.hand_length = 120
        self.current_angle = 90  # Start pointing straight up (90 degrees in math standard)

        # Title
        self.title_label = tk.Label(root, text="Drag the Hand to Rotate", font=("Arial", 14, "bold"), bg="#1e1e24", fg="#ffffff")
        self.title_label.pack(pady=15)

        # Canvas
        self.canvas = tk.Canvas(root, width=400, height=320, bg="#1e1e24", highlightthickness=0)
        self.canvas.pack()

        # Draw a decorative outer dial ring
        self.canvas.create_oval(self.center_x - 140, self.center_y - 140, 
                                self.center_x + 140, self.center_y + 140, 
                                outline="#33333a", width=4)

        # Initialize the graphical objects for the hand
        self.hand_line = None
        self.hand_palm = None
        self.center_cap = None
        
        # Draw the initial hand position
        self.update_hand_position()

        # Status readouts
        self.value_label = tk.Label(root, text="Position: 0°", font=("Helvetica", 12), bg="#1e1e24", fg="#a0a0aa")
        self.value_label.pack(pady=10)

        # Mouse Drag Binding (Anywhere on canvas updates the rotation target)
        self.canvas.bind("<B1-Motion>", self.handle_rotation)
        self.canvas.bind("<Button-1>", self.handle_rotation)

    def handle_rotation(self, event):
        """Calculate the new angle based on the cursor position relative to center."""
        dx = event.x - self.center_x
        dy = event.y - self.center_y

        # Calculate angle in radians, convert to degrees
        # Note: -dy accounts for Tkinter's inverted Y axis
        radians = math.atan2(-dy, dx)
        self.current_angle = math.degrees(radians)

        # Update visual assets
        self.update_hand_position()
        
        # Display normalized 0-360 deg readout to user
        display_deg = int((90 - self.current_angle) % 360)
        self.value_label.config(text=f"Position: {display_deg}°")

    def update_hand_position(self):
        """Redraws the pointer hand components based on the current angle."""
        # Clean old frame assets
        if self.hand_line: self.canvas.delete(self.hand_line)
        if self.hand_palm: self.canvas.delete(self.hand_palm)
        if self.center_cap: self.canvas.delete(self.center_cap)

        # Calculate tip position of the hand pointer using basic trigonometry
        rad = math.radians(self.current_angle)
        tip_x = self.center_x + self.hand_length * math.cos(rad)
        tip_y = self.center_y - self.hand_length * math.sin(rad) # subtract because Y goes down

        # 1. Draw the sleek arm/stem of the hand pointer
        self.hand_line = self.canvas.create_line(
            self.center_x, self.center_y, tip_x, tip_y, 
            fill="#ff4757", width=6, capstyle=tk.ROUND
        )

        # 2. Draw a geometric "Hand/Indicator indicator" at the tip
        # Creates a small diamond arrow shape pointing outwards
        ortho_rad = rad + math.pi / 2
        arrow_width = 10
        p1_x = tip_x + 15 * math.cos(rad)
        p1_y = tip_y - 15 * math.sin(rad)
        p2_x = tip_x + arrow_width * math.cos(ortho_rad)
        p2_y = tip_y - arrow_width * math.sin(ortho_rad)
        p3_x = tip_x - arrow_width * math.cos(ortho_rad)
        p3_y = tip_y + arrow_width * math.sin(ortho_rad)

        self.hand_palm = self.canvas.create_polygon(
            p1_x, p1_y, p2_x, p2_y, p3_x, p3_y, 
            fill="#ff4757", outline="#ff4757"
        )

        # 3. Decorative center cap pin over the pivot axis
        self.center_cap = self.canvas.create_oval(
            self.center_x - 10, self.center_y - 10, 
            self.center_x + 10, self.center_y + 10, 
            fill="#ffffff", outline="#ff4757", width=2
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = HandRotatingInterface(root)
    root.mainloop()
