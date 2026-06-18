import tkinter as tk
from tkinter import ttk
import numpy as np
from read_data import planet_datas, read_planets, read_solar, solar_datas
from stage_four import calculate_angular_position
from stage_three import calculate_orbit_radius_km
from stage_five import polar_to_cartesian


PLANET_COLORS = {
    'Mercury': '#b5b5b5',
    'Venus':   '#e8cda0',
    'Earth':   '#4fa3e0',
    'Mars':    '#c1440e',
    'Jupiter': '#c88b3a',
    'Saturn':  '#e4d191',
    'Uranus':  '#7de8e8',
    'Neptune': '#4b70dd',
    'Pluto':   '#a0866a'
}

PLANET_SIZES = {
    'Mercury': 4,
    'Venus':   6,
    'Earth':   6,
    'Mars':    5,
    'Jupiter': 14,
    'Saturn':  12,
    'Uranus':  9,
    'Neptune': 9,
    'Pluto':   3
}

CANVAS_SIZE  = 800
CENTER       = CANVAS_SIZE // 2
MARGIN       = 60  


def world_to_screen(x, y, scale):
    sx = CENTER + x * scale
    sy = CENTER - y * scale  
    return sx, sy


def draw_solar_system(canvas, system, time_days, starting=None, destination=None):
    canvas.delete("all")

    
    canvas.configure(bg='#0a0a1a')

    
    max_orbit_km = max(
        calculate_orbit_radius_km(data['orbit_radius'])
        for data in system.values()
    )
    scale = (CENTER - MARGIN) / max_orbit_km

    
    sun_r = 10
    canvas.create_oval(
        CENTER - sun_r, CENTER - sun_r,
        CENTER + sun_r, CENTER + sun_r,
        fill='#ffe066', outline='#ffcc00', width=2
    )
    canvas.create_text(CENTER, CENTER + sun_r + 10, text='Sun', fill='#ffe066', font=('Arial', 8))

    
    for planet, data in system.items():
        orbit_km = calculate_orbit_radius_km(data['orbit_radius'])
        orbit_px = orbit_km * scale

        
        canvas.create_oval(
            CENTER - orbit_px, CENTER - orbit_px,
            CENTER + orbit_px, CENTER + orbit_px,
            outline='#1a1a3a', width=1
        )

        
        angle = calculate_angular_position(data['period'], time_days)
        x_km, y_km = polar_to_cartesian(orbit_km, angle)
        sx, sy = world_to_screen(x_km, y_km, scale)

        
        r     = PLANET_SIZES.get(planet, 5)
        color = PLANET_COLORS.get(planet, '#ffffff')

        
        if planet == starting:
            canvas.create_oval(sx-r-4, sy-r-4, sx+r+4, sy+r+4, outline='#00ff00', width=2)
        if planet == destination:
            canvas.create_oval(sx-r-4, sy-r-4, sx+r+4, sy+r+4, outline='#ff4444', width=2)

        canvas.create_oval(sx-r, sy-r, sx+r, sy+r, fill=color, outline='white', width=1)
        canvas.create_text(sx, sy - r - 8, text=planet, fill='white', font=('Arial', 7))

    
    if starting and destination and starting in system and destination in system:
        angle1  = calculate_angular_position(system[starting]['period'], time_days)
        orbit1  = calculate_orbit_radius_km(system[starting]['orbit_radius'])
        x1, y1  = polar_to_cartesian(orbit1, angle1)
        sx1, sy1 = world_to_screen(x1, y1, scale)

        angle2  = calculate_angular_position(system[destination]['period'], time_days)
        orbit2  = calculate_orbit_radius_km(system[destination]['orbit_radius'])
        x2, y2  = polar_to_cartesian(orbit2, angle2)
        sx2, sy2 = world_to_screen(x2, y2, scale)

        canvas.create_line(sx1, sy1, sx2, sy2, fill='#00ff88', width=1, dash=(4, 4))


def build_ui(system):
    root = tk.Tk()
    root.title("Solar System Simulator")
    root.configure(bg='#0a0a1a')
    root.resizable(False, False)

    planet_names = list(system.keys())

    
    controls = tk.Frame(root, bg='#0a0a1a', padx=12, pady=12)
    controls.pack(side=tk.LEFT, fill=tk.Y)

    tk.Label(controls, text="Solar System Simulator",
             bg='#0a0a1a', fg='#ffe066',
             font=('Arial', 13, 'bold')).pack(pady=(0, 16))

    
    tk.Label(controls, text="Time (days):", bg='#0a0a1a', fg='white',
             font=('Arial', 10)).pack(anchor='w')
    time_var = tk.StringVar(value="36500")
    time_entry = tk.Entry(controls, textvariable=time_var, width=14,
                          bg='#1a1a3a', fg='white', insertbackground='white',
                          font=('Arial', 10))
    time_entry.pack(pady=(2, 12), anchor='w')

    
    tk.Label(controls, text="Starting planet:", bg='#0a0a1a', fg='white',
             font=('Arial', 10)).pack(anchor='w')
    start_var = tk.StringVar(value=planet_names[2])  # Earth
    ttk.Combobox(controls, textvariable=start_var,
                 values=planet_names, width=12,
                 state='readonly').pack(pady=(2, 12), anchor='w')

    
    tk.Label(controls, text="Destination planet:", bg='#0a0a1a', fg='white',
             font=('Arial', 10)).pack(anchor='w')
    dest_var = tk.StringVar(value=planet_names[4])  # Jupiter
    ttk.Combobox(controls, textvariable=dest_var,
                 values=planet_names, width=12,
                 state='readonly').pack(pady=(2, 12), anchor='w')

    
    canvas = tk.Canvas(root, width=CANVAS_SIZE, height=CANVAS_SIZE, bg='#0a0a1a',
                       highlightthickness=0)
    canvas.pack(side=tk.RIGHT)

    
    def on_draw():
        try:
            days = float(time_var.get())
        except ValueError:
            status_var.set("Invalid number of days!")
            return

        start = start_var.get()
        dest  = dest_var.get()

        if start == dest:
            status_var.set("Starting and destination planets must differ!")
            return

        draw_solar_system(canvas, system, days, start, dest)
        status_var.set(f"Showing day {int(days)} — {start} → {dest}")

    tk.Button(controls, text="Draw", command=on_draw,
              bg='#4fa3e0', fg='white', font=('Arial', 11, 'bold'),
              relief='flat', padx=10, pady=4).pack(pady=(4, 16), anchor='w')

    
    status_var = tk.StringVar(value="Enter a time and press Draw.")
    tk.Label(controls, textvariable=status_var, bg='#0a0a1a', fg='#aaaaaa',
             font=('Arial', 8), wraplength=140).pack(anchor='w')

    
    tk.Label(controls, text="Legend", bg='#0a0a1a', fg='#ffe066',
             font=('Arial', 10, 'bold')).pack(pady=(24, 4), anchor='w')
    tk.Label(controls, text=" Starting planet", bg='#0a0a1a', fg='white',
             font=('Arial', 8)).pack(anchor='w')
    tk.Label(controls, text=" Destination planet", bg='#0a0a1a', fg='white',
             font=('Arial', 8)).pack(anchor='w')
    tk.Label(controls, text="╌╌ Journey path", bg='#0a0a1a', fg='#00ff88',
             font=('Arial', 8)).pack(anchor='w')

    
    on_draw()

    root.mainloop()


if __name__ == "__main__":
    planets = read_planets("Planetary_Data.txt")
    planet_data, earth_mass = planet_datas(planets)

    solar_system = read_solar("Solar_System_Data.txt")
    system= solar_datas(solar_system)

    build_ui(system)