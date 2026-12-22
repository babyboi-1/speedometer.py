import time
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label 
from kivy.uix.button import Button
from kivy.core.audio import SoundLoader
from Interface import CycleInterface
from gps_sensor import GPSSensor
from wakati import MyTime
from speed_calculator import calculate_distance,calculate_speed,calculate_duration
from logger_excel import speedometer_data
try:
    from android.permissions import request_permissions, Permission
except ImportError:
    request_permissions = None
    Permission = None
class CycleApp(App):
    def build (self):
        self.beep=SoundLoader.load("beep.wav")
        if self.beep:
            self.beep.loop=True
        else:
            print("Could not load beep.wav")
        self.speed_max=60
        self.speed=0
        self.speed_history=[]
        self.total_distance=0
        self.journey_time=MyTime()
        self.previous_location=None
        self.previous_time=None
        self.gps_running=False
        self.sensor=None
        self.screen=CycleInterface()
        self.screen.start_button.bind(
            on_press=self.start_gps
        )
        self.screen.stop_button.bind(
            on_press=self.stop_gps
        )
        return self.screen
    def start_gps(self,instance):
        if self.gps_running:
            return
        if request_permissions is None:
            self.screen.speed_label.text = "GPS requires Android"
            return

        request_permissions(
            [
                Permission.ACCESS_FINE_LOCATION,
                Permission.ACCESS_COARSE_LOCATION
            ],
            self.permission_callback
        )
    def permission_callback(self, permissions, grants):
        if all(grants):
            Clock.schedule_once(self.start_gps_after_permission)
        else:
            self.screen.speed_label.text = "Location permission denied"
    def start_gps_after_permission(self, dt):
        try:
           self.sensor = GPSSensor(self.on_location)
           self.sensor.start()
           self.gps_running = True
           self.speed_history = []
           self.screen.plot.points = []
           self.screen.graph.opacity = 0
           self.screen.graph.disabled = True
           self.journey_time.start()
           self.previous_location = None
           self.previous_time = None
           self.total_distance = 0
           self.screen.distance_label.text = "Distance:0.00km"
           self.screen.speed_label.text = "Waiting for GPS..."

        except Exception as error:
            self.screen.speed_label.text = f"GPS error: {error}"
    def stop_gps(self,instance):
        if not self.gps_running:
            return
        self.journey_time.stop()
        duration = calculate_duration(
        self.journey_time.clock_start,
        self.journey_time.clock_stop
    )

        self.screen.display_time(duration)
        if self.sensor is not None:
            self.sensor.stop()
            self.sensor=None
        self.gps_running=False
        if self.beep:
                self.beep.stop()
        self.previous_location=None
        self.previous_time=None
        self.speed=0
        self.screen.speed_label.text="GPS stopped"
        if self.speed_history:
            self.screen.display_graph(self.speed_history)
    def on_location(self,**kwargs):
        latitude=kwargs.get("lat")
        longitude=kwargs.get("lon")
        if latitude is None or longitude is None:
            return
        if not self.gps_running:
            return
        Clock.schedule_once(
            lambda dt:self.process_location(
                float(latitude),float(longitude)
            )
        )
    def process_location(self,latitude,longitude):
        if not self.gps_running:
            return
        current_time=time.monotonic()
        if self.previous_location is not None:
            old_lat,old_lon=self.previous_location
            distance=calculate_distance(
                old_lat,old_lon,
                latitude,longitude
            )
            elapsed_time=current_time-self.previous_time
            new_speed=calculate_speed(
                distance,elapsed_time
            )
            if new_speed > 100:
                self.previous_location = (latitude,longitude)
                self.previous_time = current_time
                return
            self.speed=new_speed
            journey_elapsed=current_time - self.journey_time.clock_start
            self.speed_history.append(
                (journey_elapsed,self.speed)
            )
            speedometer_data(
                self.speed,
                elapsed_time
            )
            self.screen.display_speed(self.speed)
            if self.speed >= self.speed_max:
                if self.beep and self.beep.state !="play":
                    self.beep.play()
            else:
                if self.beep:
                    self.beep.stop()
            self.total_distance += distance
            self.screen.distance_label.text=(
                f"Distance : {self.total_distance/1000:.2f}km"
            )
        self.previous_location=(latitude,longitude)
        self.previous_time= current_time
if __name__ == "__main__":
    CycleApp().run()