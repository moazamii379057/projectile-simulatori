import tkinter as tk
from tkinter import ttk, messagebox

from projectile import Projectile 
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np
from projectile import Projectile

class ProjectileApp:
   def __init__(self, window):
      self.window = window
      self.window.title("Projectile Motion simulator")
      self.window.geometry("700x600")
      self.simulation_mode = tk.IntVar()
      self.simulation_mode.set(1)
      self.create_widgets()
   
   









   def create_widgets(self):


#کد های مربوط به انتخاب مقاومت هوا و بدون مقاومت هوا
      self.simulation_mode = tk.IntVar()             #مکتغیر مخصوص در کتابخانه تک ایبنتر که عدد صحیح را نگه دارد
      self.simulation_mode.set(1)             
#این یعنی اگر کاربر هیسچی انتخاب نکرد مقدار پیش فرض را گزینه 1 در نظربگیر
      
#عنوان
      title = ttk.Label(
      self.window,
      text="Projectile Motion Simulator",
      font=("Arial", 18, "bold")
)
      title.grid(
      row=0,
      column=0,
      columnspan=2,
      pady=(0,20)
)

#ورودی

      ttk.Label(
      self.window,
      text="Initial speed(m/s)"
).grid(
      row=1,
      column=0,
      padx=10,
      pady=5
)
      self.speed_entry = ttk.Entry(self.window)
    
      self.speed_entry.grid(
      row=1,
      column=1
)
#ورودی زاویه

      ttk.Label(
      self.window,
      text="Launch Angle(degree)"
).grid(
      row=2,
      column=0
   
)
      self.angle_entry = ttk.Entry(self.window)
    
      self.angle_entry.grid(
      row=2,
      column=1
)
#ارتفاع اولیه

      ttk.Label(
      self.window,
      text="Initial Height (m)"
).grid(
      row=3,
      column=0
)
      self.height_entry = ttk.Entry(self.window)
    
      self.height_entry.grid(
      row=3,
      column=1
)
#شتاب گرانشس
      ttk.Label(
      self.window,
      text="Gravity"
).grid(
       row=4,
      column=0
)
      self.gravity_entry = ttk.Entry(self.window
    )
      self.gravity_entry.insert(
       0,
      "9.81"
)
      self.gravity_entry.grid(
      row=4,
      column=1
)

# انتختاب حالت تاثیر مقاومت هوا بلعد زدن دکمهrun simulation
      ttk.Label(
      self.window,
      text="simulation Mode"
).grid(
      row=5,
      column=0,
      pady=10
)
      self.no_drag_radio = ttk.Radiobutton(
      self.window,
      text="No Air Resistance",
      variable= self.simulation_mode,
       value=1,
       command=self.update_drag_fields
)
      self.no_drag_radio.grid(
      row=6,
      column=0,
      columnspan=2
)
      self.drag_radio = ttk.Radiobutton(
      self.window,
      text="with Air Resistance",
      variable= self.simulation_mode,
      value=2,
      command=self.update_drag_fields
)
      self.drag_radio.grid(
      row=7,
      column=0,
      columnspan=2
)

#ورودی های مربیوط به زملنی که کاربر مقاومت هوا را تاثیر داد
      self.mass_label = ttk.Label(
      self.window,
      text="Mass(kg)"
)
      self.mass_entry = ttk.Entry(
      self.window
)

      self.cd_label = ttk.Label(
      self.window,
      text="Drag Coefficient"
)
      self.cd_entry = ttk.Entry(
      self.window
)

      self.area_label = ttk.Label(
      self.window,
      text="Area"
)
      self.area_entry = ttk.Entry(
      self.window
)
      self.update_drag_fields()

#دکمه
      run_button = ttk.Button(
      self.window,
       text="Run Simulation",
      command=self.run_simulation
)
      run_button.grid(
      row=12,
      column=0,
      columnspan=2,
      pady=20
)

      run_button = ttk.Button(
      self.window,
      text="RESET",
      command=self. reset_fields

)
      run_button.grid(
      row=13,
      column=0,
      columnspan=2,
      pady=20
)

#نمایش نتایج
      self.results_button = ttk.Button(
          self.window,
          text="show_results",
          command=self.show_results
    )   
      self.results_button.grid(
      row=11,
      column=0,
      pady=10
   ) 


   def update_drag_fields(self):
      if self.simulation_mode.get() == 1:
         self.mass_label.grid_remove()
         self.mass_entry.grid_remove()

         self.cd_label.grid_remove()
         self.cd_entry.grid_remove()

         self.area_label.grid_remove()
         self.area_entry.grid_remove()
      
      else:
          self.mass_label.grid(
             row=8,
             column=0,
             padx=10,
             pady=5
          )
          self.mass_entry.grid(
             row=8,
             column=1
          )

          self.cd_label.grid(
             row=9,
             column=0,
             padx=10,
             pady=5
          )
          self.cd_entry.grid(
             row=9,
             column=1
          )

          self.area_label.grid(
             row=10,
             column=0,
             padx=10,
             pady=5
          )
          self.area_entry.grid(
             row=10,
             column=1
          )

   def reset_fields(self):
      self.speed_entry.delete(0, tk.END)
      self.angle_entry.delete(0, tk.END)

#ساخت تاتبع مربوط به دکمه ها
   def run_simulation(self):
     try:
       #گرفتن ورودی های اصلی
       speed = float(self.speed_entry.get())
       angle = float(self.angle_entry.get())
       height = float(self.height_entry.get())
       gravity = float(self.gravity_entry.get())
#گرفتن حالت انتخاب شده
       mode = self.simulation_mode.get()
#گرفتن ورودی های حالتی که کاربر حالت با مقاومت هوا خواست
      # mass = float(mass_entry.get())
       #drag_coefficient = float(drag_entry.get())
       #area = float(area_entry.get())


       self.projectile = Projectile(
       speed,
       angle,
       height,
       gravity
       )

       if self.simulation_mode.get() == 1:
         times, x, y = self.projectile.simulate_trajectory()

       else:
          mass = float(
             self.mass_entry.get()
          )
 
          cd = float(
             self.cd_entry.get()
          )

          area = float(
             self.area_entry.get()
          )
          times, x, y = self.projectile.simulate_with_drag(
          mass,
          cd,
          area
       )
          
       #self.results_label.config(
       #text=
       #f"Flight Time: {self.projectile.calculate_time_of_flight():.2f}s\n"
       #f"Maximum Height: {self.projectile.calculate_max_height():.2f}m\n"
       #f"Range: {self.projectile.calculate_range():.2f}m"
    #)
    #رسم نمودار ها و نامگذاری انها
       plt.figure(
        figsize=(8,5)
    )
       plt.plot(
       x,
       y
    )
       plt.xlabel(
       "Distance (m)"
    )
       plt.ylabel(
       "Height (m)"
    )
       plt.title(
       "Projectile Trajectory"
    )
       plt.grid()
       plt.close()
       self.animate_projectile(
        x,
        y
    )
    
     except ValueError: 

      messagebox.showerror(
        "Input Error",
         "Please enter valid numeric values")

   def show_results(self):
       
       
      result_window = tk.Toplevel(self.window)
      result_window.title("simulation results")
      result_window.geometry("400x500")



      vx, vy = self.projectile.calculate_velocity_components()
      flight_time = self.projectile.calculate_time_of_flight()
      max_height = self.projectile.calculate_max_height()
      range_x = self.projectile.calculate_range()


      

      results = (
           f"flight Time: {self.projectile.calculate_time_of_flight():.2f} s\n"
           f"Maximum Height: {self.projectile.calculate_max_height():.2f} m\n"
           f"Range: {self.projectile.calculate_range():.2f} m"
      )



      label = ttk.Label(
         result_window,
         text=results,
         font=("Arial", 16, "bold")
      )
      label.grid(
         row=0,
         column=0,
         padx=20,
         pady=20
      )


      
      
      
      

      








    








   #ایبجاد انمیشن
   def animate_projectile(self, x_points, y_points):
       fig, ax  = plt.subplots(figsize=(8,5))
       ax.set_xlim(
          min(x_points),
          max(x_points)+5
    )
       ax.set_ylim(
          min(y_points),
          max(y_points)+5
       )
       ax.set_xlabel("Distance (m)")
       ax.set_ylabel("Height(m)")
       ax.set_title("Projectile Animation")

       ax.grid(True)


       line, = ax.plot(
         [],
         [],
         linewidth=2
    )

       point, = ax.plot(
       [],
       [],
       "ro",
       
      
       markersize=8
    )

       def update(frame):

         line.set_data(
         x_points[:frame + 1],
         y_points[:frame + 1]

)
         point.set_data(
            [x_points[frame]],
            [y_points[frame]]
    )
         return line, point

       animation = FuncAnimation(
           fig,
           update,
           frames=len(x_points),
           interval=20,
           blit=True,
           repeat=False
       )
    
       plt.show()



if __name__ == "__main__":
        root = tk.Tk()
        app = ProjectileApp(root)

        root.mainloop()
   
     
     
    

 



