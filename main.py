#گرفتن ورودی و نمایش نتایج
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from projectile import Projectile

#گرفتن ورودی از کاربر سرعت اولیه و زاویه ارتفاع  زمان
intial_peed = float(input("سرعت اولیه را وارد کنید(m/s)"))
launch_angle = float(input("زاویه پرتاب را وارد کنید(degrees): "))
initial_height = float(input("ارتفاع اولیه را وارد کنید(m):"))
gravity = float(input("شتاب گرانش را وارد کنید(m/s^2):"))
time_step = float(input("زمان را وارد کنید(s):"))



projectile = projectile(
    initial_speed,
    launch_angle,
    initial_height,
    gravity,
    time_step
    
)

print("اطلاعات پرتابه")
print(f"سرعت اولیه: {projectile.initial_speed} m/s")
print(f"زاویه: {projectile.launch_angle} درجه")
print(f"ارتفاع اولیه: {projectile.initial_height} m")
print(f"گرانش:{projectile.gravity}m/s^2")

flight_time = projectile.calculate_time_of_flight()
print(f"زمان پرواز: {flight_time: .2f}s")

maximum_height = projectile.calculate_maximum_height()
print(f"بیشترین ارتفاع: {maximum_height: .2f} m")

horizontal_range = projectile.calculate_range()
print(f"برد افقی: {horizontal_range: .2f} m")

time = 1 
x, y = projectile.calculate_position(time)

print(f"در زمان {time} ثانیه")
print(f"x = {x:2f} m")
print(f"y = {y:3f} m")

choice = int(input("enter your choice: "))

if choice == 1:
    times, x_points, y_points = projectile.simulate_trajectory()
elif choice == 2:
    mass = float(input("جرم را وارد کنید (kg):"))
    cd = float(input("ضریب درگ را وارد گنید:"))
    A = float(input("سطح مقطع را وارد کنید (m^2)"))
    times, x_points, y_points = projectile.simulate_with_drag(
        mass,
        cd,
        A
    )

else:
    print("Imvalid choice!")
    exit()
print("=" * 35)
print("projectile Motion Simulation")
print("=" * 35)

print("1 - Analytical(No Air Resistance)")
print("2 - Numerical (with Air Resistance)")

print(f"\nتعداد نقاط مسیر:{len(x_points)}")
#نمایش خلاصه نتایج شبیه سازی
print("\n" + "="*40)
print("    simulation results")
print("="*40)

print(f"simulation mode :{"Analytical" if choice == 1 else "with Air Resistance"}")
print(f"Initial speed    :{projectile.initial_speed:.2f}m/s")
print(f"Launch Angle     :{projectile.launch_angle_deg:.2f}")
print(f"Initial Height    :{projectile.initial_height:.2f}m")
print(f"Gravity           :{projectile.gravity:.2f}m/s^2")

print(f"Flight Time       :{projectile.calculate_time_of_flight():.2f}s")
print(f"Maximum Height     :{projectile.calculate_maximum_height():.2f}m")
print(f"Range              :{projectile.calculate_range():.2f}m")
#رسم نمودار
plt.figure(figsize=(10, 6))
plt.plot(x_points,
          y_points,
          color="blue",
          
          linewidth=2,
          label="Trajectory"
          )
plt.scatter(
    x_points[0],
    y_points[0],
    color="green",
    s=80,
    label="Landing point"
)
plt.scatter(
    x_points[-1],
    y_points[-1],
    color="red",
    s=80,
    label="Landing point"
)
max_y = max(y_points)
max_index = y_points.index(max_y)
max_x = x_points[max_index]

plt.scatter(
    max_x,
    max_y,
    color="orange",
    s=120,
    label="Maximum Heiht"
)
plt.annotate(
    "Maximum Height",
    xy=(max_x, max_y),
    xytext=(max_x + 2, max_y + 2),
    arrowprops=dict(arrowstyle="->")
)

plt.title("projectile Motion")
plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Height(m)")
plt.grid(True)
plt.text(
    0,
    maximum_height,
    f"max Height = {maximum_height:.2f} m"
)
plt.text(
    horizontal_range * 0.55,
    0,
    f"Range = {horizontal_range:.2f}m"
)
plt.text(
    horizontal_range * 0.55,
    maximum_height * 0.9,
    f"Fight Time = {flight_time:.2f}s"
)
plt.legend

#تعریف هدف ایا به هدف برخورد میکند  و اینکخ چقدر فاصله داشته
#تعرف هدف
target_x = 30
target_y = 5



#رسم  انمیشن
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(0, max(x_points) + 5)
ax.set_ylim(0, max(y_points) + 5)

line, = ax.plot([], [], lw=2, color="blue")
rocket, = ax.plot([], [], marker="o", markersize=10, color="red")
#نمایش هدف روی نمودار
target, = ax.plot(
    target_x,
    target_y,
    marker="x",
    markersize=12,
    color="green",
    linestyle="None",
    label="Target"
)
def update(frame):
    line.set_data(x_points[:frame], y_points[:frame])
    rocket.set_data([x_points[frame]], [y_points[frame]])
    #برسی برخورد با فرمول فاصله دو نقطه
    distance = ((x_points[frame] - target_x)**2 + (y_points[frame] - target_y)**2)**0.5
    #شرط برخورد
    if distance < 1:
       ax.set_title("HIT TARGET!🎯")
       # پس از برخورد متوقف بشه این کد هم یعنی اکر xوyخیلی نزدیک بود یعنی برخور کرده
    if abs(x_points[frame] - target_x) < 1 and abs(y_points[frame] - target_y) < 1:
        ax.set_title("HIT TARGET!🎯")
        ani.event_source.stop()
    return rocket, line

ani = FuncAnimation(
    fig,
    update,
    frames=len(x_points),
    interval=20,
    blit=True,
    repeat=False
)




plt.show()
