
import tkinter as tk
import math
import random
import time


LYRICS = [
    "Got nothing to hide no more",
    "I don't know where to start",
    "But to show you the shape of my heart",
    "I'm lookin' back on things I've done",
    "I never wanna play the same old part",
    "I'll keep you in the dark",
    "Now let me show you the shape of my heart",
]

DELAYS = [0.3, 4.0, 9.0, 19.0, 25.5, 31.5, 35.0]

X_POSITIONS = [400, 700, 400, 550, 700, 400, 700]

Y_POSITIONS = [1100] * 7

KARAOKE_SPEEDS = [5, 5, 6, 5, 4, 4, 5]

BOX_COLORS = [
    "#FF0000",
    "#E60000",
    "#CC0000",
    "#FF1A1A",
    "#FF3333",
    "#B30000",
    "#FF4D4D",
]

PARTICLE_COLORS = [
    "#FFB6C1",
    "#FFC0CB",
    "#DC143C",
    "#FFF0F5",
    "#FF69B4",
    "#FF1493",
    "#FF6B6B",
]

BACKGROUND = "#010101"

def darken(hex_color, factor=0.4):
    r = int(hex_color[1:3], 16)
    g = int(hex_color[3:5], 16)
    b = int(hex_color[5:7], 16)

    return (
        f"#{int(r * factor):02x}"
        f"{int(g * factor):02x}"
        f"{int(b * factor):02x}"
    )

class HeartParticle:

    def __init__(self, canvas, screen_w, screen_h):
        self.canvas = canvas

        self.size = random.randint(10, 25)
        self.w = self.size
        self.h = self.size * 0.9

        self.x = random.randint(0, screen_w)
        self.y = float(screen_h + 20)

        self.dy = random.uniform(1.5, 4.0)
        self.dx = random.uniform(-1.0, 1.0)

        self.color = random.choice(PARTICLE_COLORS)
        self.gone = False

        self.points = self.gen_heart_points()

        self.poly = self.draw_heart(
            self.x,
            self.y,
            fill=self.color,
            outline=""
        )

    def gen_heart_points(self):
        pts = []

        for i in range(30):
            t = 2 * math.pi * i / 30

            x = 16 * math.sin(t) ** 3

            y = -(
                13 * math.cos(t)
                - 5 * math.cos(2 * t)
                - 2 * math.cos(3 * t)
                - math.cos(4 * t)
            )

            pts.append((x / 17, y / 17))

        return pts

    def draw_heart(self, ox, oy, **kwargs):
        cx = ox + self.w / 2
        cy = oy + self.h / 2

        flat = []

        for hx, hy in self.points:
            flat.extend([
                cx + hx * self.w / 2,
                cy + hy * self.h / 2
            ])

        return self.canvas.create_polygon(
            flat,
            smooth=True,
            **kwargs
        )

    def update(self):
        if self.gone:
            return

        self.dx += random.uniform(-0.1, 0.1)
        self.dx = max(-1.5, min(1.5, self.dx))

        self.x += self.dx
        self.y -= self.dy

        self.canvas.move(self.poly, self.dx, -self.dy)

        if self.y + self.h < -10:
            self.gone = True
            self.canvas.delete(self.poly)


class FloatingHeart:

    HEART_POINTS = 80

    UNIFORM_W = 400
    UNIFORM_H = 360

    def __init__(
        self,
        canvas,
        text,
        color,
        screen_w,
        screen_h,
        manual_x=None,
        manual_y=None,
        type_speed=5
    ):

        self.canvas = canvas
        self.color = color
        self.gone = False

        if "lookin' back on things I've done" in text:
            self.font = ("Segoe UI", 26, "bold")
            self.heart_w = self.UNIFORM_W * 1.6
            self.heart_h = self.UNIFORM_H * 1.6
        else:
            self.font = ("Segoe UI", 18, "bold")
            self.heart_w = self.UNIFORM_W
            self.heart_h = self.UNIFORM_H

        self.full_text = text
        self.shown_chars = 0

        self.char_interval = max(1, type_speed)
        self.char_timer = 0

        
        self.x = (
            manual_x
            if manual_x is not None
            else (screen_w - self.heart_w) / 2
        )

        self.y = float(
            min(manual_y, screen_h + 20)
            if manual_y is not None
            else screen_h + 20
        )

        self.speed = 2.2

        self.text_offset_y = self.heart_h * 0.03

        self.points = self.gen_heart_points()

       
        self.shadow = self.draw_heart(
            self.x + 5,
            self.y + 5,
            fill=darken(color, 0.3),
            outline=""
        )

       
        self.rect = self.draw_heart(
            self.x,
            self.y,
            fill=color,
            outline=""
        )

      
        self.label = self.canvas.create_text(
            self.x + self.heart_w / 2,
            self.y + self.heart_h / 2 + self.text_offset_y,
            text="",
            font=self.font,
            fill="#FFFFFF",
            anchor="center",
            justify="center",
            width=self.heart_w * 0.55
        )

    def gen_heart_points(self):
        pts = []

        for i in range(self.HEART_POINTS):
            t = 2 * math.pi * i / self.HEART_POINTS

            x = 16 * math.sin(t) ** 3

            y = -(
                13 * math.cos(t)
                - 5 * math.cos(2 * t)
                - 2 * math.cos(3 * t)
                - math.cos(4 * t)
            )

            pts.append((x / 17, y / 17))

        return pts

    def draw_heart(self, ox, oy, **kwargs):
        cx = ox + self.heart_w / 2
        cy = oy + self.heart_h / 2

        flat = []

        for hx, hy in self.points:
            flat.extend([
                cx + hx * self.heart_w / 2,
                cy + hy * self.heart_h / 2
            ])

        return self.canvas.create_polygon(
            flat,
            smooth=True,
            **kwargs
        )

    def update(self):

        if self.gone:
            return

        
        self.y -= self.speed

        self.canvas.move(
            self.shadow,
            0,
            -self.speed
        )

        self.canvas.move(
            self.rect,
            0,
            -self.speed
        )

        self.canvas.move(
            self.label,
            0,
            -self.speed
        )

        
        self.char_timer += 1

        if (
            self.char_timer >= self.char_interval
            and self.shown_chars < len(self.full_text)
        ):

            self.char_timer = 0
            self.shown_chars += 1

            self.canvas.itemconfigure(
                self.label,
                text=self.full_text[:self.shown_chars]
            )

       
        if self.y + self.heart_h < -20:

            self.gone = True

            self.canvas.delete(self.shadow)
            self.canvas.delete(self.rect)
            self.canvas.delete(self.label)


class HeartAnimation:

    def __init__(self, root):

        self.root = root

        self.root.title("Shape of My Heart")
        self.root.configure(bg=BACKGROUND)

        # Fullscreen
        self.root.attributes("-fullscreen", True)

        self.screen_w = self.root.winfo_screenwidth()
        self.screen_h = self.root.winfo_screenheight()

        self.canvas = tk.Canvas(
            self.root,
            width=self.screen_w,
            height=self.screen_h,
            bg=BACKGROUND,
            highlightthickness=0
        )

        self.canvas.pack(fill="both", expand=True)

       
        self.hearts = []
        self.particles = []

        self.start_time = time.monotonic()

        self.next_lyric = 0

        self.running = True
        self.frame = 0

        
        self.root.bind("<Escape>", self.close)
        self.root.bind("<F11>", self.toggle_fullscreen)

       
        self.animate()

    def spawn_heart(self, index):

        heart = FloatingHeart(
            canvas=self.canvas,
            text=LYRICS[index],
            color=BOX_COLORS[index],
            screen_w=self.screen_w,
            screen_h=self.screen_h,
            manual_x=X_POSITIONS[index],
            manual_y=Y_POSITIONS[index],
            type_speed=KARAOKE_SPEEDS[index]
        )

        self.hearts.append(heart)

    def spawn_particle(self):

        particle = HeartParticle(
            self.canvas,
            self.screen_w,
            self.screen_h
        )

        self.particles.append(particle)

    def animate(self):

        if not self.running:
            return

        self.frame += 1

        elapsed = time.monotonic() - self.start_time

        
        while (
            self.next_lyric < len(DELAYS)
            and elapsed >= DELAYS[self.next_lyric]
        ):

            self.spawn_heart(self.next_lyric)
            self.next_lyric += 1

        
        if self.frame % 7 == 0:
            self.spawn_particle()

        
        for heart in self.hearts[:]:

            heart.update()

            if heart.gone:
                self.hearts.remove(heart)

        
        for particle in self.particles[:]:

            particle.update()

            if particle.gone:
                self.particles.remove(particle)

        
        self.root.after(16, self.animate)

    def toggle_fullscreen(self, event=None):

        current = self.root.attributes("-fullscreen")

        self.root.attributes("-fullscreen", not current)

    def close(self, event=None):

        self.running = False
        self.root.destroy()


if __name__ == "__main__":

    root = tk.Tk()

    app = HeartAnimation(root)

    root.mainloop()
