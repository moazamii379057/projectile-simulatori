#محاسبات فیزیکی
import math

class Projectile:
    """
    کلاس مربوط به پرتابه
    این کلاس اطلاعات اولیه  پرتابله را نگه داریب میکگند
    و در مراحل بعد محاسبات فیزیکی را انجام خواهد داد
    """
    def __init__(
            self,
            initial_speed,
            launch_angle,
            initial_height=0,
            gravity=9.81,
            time_step=0.01
            ):
        
        self.initial_speed = initial_speed
        self.launch_angle = launch_angle
        self.initial_height = initial_height
        self.gravity = gravity
        self.time_step = time_step

        # تابع محاسبه مولفه افقی و عمودی سرعت اولیه
    def calculate_velocity_components(self): 
        angle_rad = math.radians(self.launch_angle) 
        vx = self.initial_speed * math.cos(angle_rad) 
        vy = self.initial_speed * math.sin(angle_rad)
        return vx , vy
    #محاسبه زمان پرواز
    def calculate_time_of_flight(self):
        #فرمول = زمان =2ضربدر سرعت عمودی تقسیم بر شتاب گرانش
        #محاسبه مولفه قاعم
        _, vy = self.calculate_velocity_components()
        #حل معادله حرکت عمودی
        a = -0.5 * self.gravity
        b = vy
        c = self.initial_height
        discriminant = b**2 - 4*a*c
        if discriminant < 0:
            return 0
        time1 = (-b + math.sqrt(discriminant)) / (2*a)
        time2 = (-b - math.sqrt(discriminant)) / (2*a)
        return max(time1 , time2)

    #محاسبه بیشترین ارتفاع
    def calculate_max_height(self):
        # دریافت مولفه عمودی سرعت
        _, vy = self.calculate_velocity_components()
        height = (
            self.initial_height + (vy**2)/(2*self.gravity)
        )
        return height
        
    #محاسبه برد افقی
    #برای بهینه سازی کد از فرمول ساده تر اسیتفاده میکنیم
    def calculate_range(self):
        #دریافت سرعت افقی
        vx, _ =self.calculate_velocity_components()
        #دریافت زمان پرواز
        flight_time = self.calculate_time_of_flight()
        #محاسبه برد


        horizontal_range = vx * flight_time
        return horizontal_range
    
    #محاسبه  موقعیت پرتابه در یکگ زمان مشخص
    def calculate_position(self, time):
        #دریافت سرعت اولیه
        vx, vy = self.calculate_velocity_components()

        #محاسبه مختصات افقی
        x = vx * time
        #محاسبه مختصات عمودی
        y = (
            self.initial_height
            + vy * time
            - 0.5 * self.gravity * time ** 2
        )
        return x , y
    #شبیه سازی مسیر کامل پر تابه
    def simulate_trajectory(self):
        flight_time = self.calculate_time_of_flight()
        #لیست ذخیره نقاط
        times = []
        x_points = []
        y_points = []
        
        
        time = 0
        
        while time <= flight_time: 
            x, y = self.calculate_position(time)
        #ذخیره نقاط
            times.append(time)
            x_points.append(x)
            y_points.append(y)
        

        #افزایش زمان
            time += self.time_step
        return times, x_points, y_points

#تابع مقاومت هوا
    def simulate_with_drag(self, mass, drag_coefficient, area):
      rho = 1.25
      x = 0
      y = self.initial_height

      vx, vy = self.calculate_velocity_components()

#برای ذخیره تایج سه تا لیست میسازیم
      times = []
      x_points = []
      y_points = []

#زمان شروع شبه سازی
      time = 0                        

 #تا وقتی پرتتابه بالای زمین است شبیه سازی ادامه یابدحلقه موقعیت زمان و مکان را در لیست ها ذخیره میکند
      while y >= 0:
          times.append(time)
          x_points.append(x)
          y_points.append(y)
        
      #در حرکت افقی  بدونه مقاومت هواسرعت د ر هر لحظه ثابت است ولی وقتی مقاومت  هوا است در هر لحظه از سرعت افقی به اندازه ضریب مقاومت هوا کم میشه در حرکت قاعم از سرعت عمودی زمانی که مقاومت هوا وجود داشت از سرعت عمودی هم نیروی گرانش کم میشه هم ضریب مقاومت هوا
    #محاسبه سرعت کل برایب فرمول نیروی مقاومت هوا
          speed = math.sqrt(vx**2 + vy**2)\
          
#جلوگیری از تقسیم بر صفر
          if speed == 0:
            break


    #حالا استفاه از فرمول
          fd = 0.5 * rho * drag_coefficient * area * speed**2
   
 #به دست اوردن مولفه های افقی و عمودی مقاومت هوا
          fx = -fd * (vx / speed)
          fy = -fd * (vy / speed)
    #مولفه اتفقی و عمودی شتاب
          ax = (fx / mass)
          ay = (fy / mass - self.gravity)
    #استفاده از روش اویلربرای به دست اوردن سرعت جدید  فرمول =سرعت جدید مساوی سرعت قدیم +شتاب در زمان
          vx = vx + ax * self.time_step
          vy = vy + ay * self.time_step
    #بروز رسانی موقعیبت های جدید
          x = x + vx * self.time_step
          y = y + vy * self.time_step


          #vx = vx - drag_coefficient * vx * self.time_step
         # vy = vy -(self.gravity + drag_coefficient * vy ) * self.time_step
        #محاسبه موقعیت های جدید
          x = x + vx * self.time_step
          y = y + vy * self.time_step
        #جلو بردن زمان در حین حرکت
          time += self.time_step
        #خروجی که به ما میده زمان موقعیت افقی و عمودی
        
    
      return times, x_points, y_points
    