from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy_garden.graph import Graph,MeshLinePlot
class CycleInterface (BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.speed_max = 60
        self.speed_limit_label = Label(
                    text="",
                    font_size=22,
                    bold=True
                )
        self.orientation="horizontal"
        self.padding=40
        self.spacing=30
        speed_section=BoxLayout(
            orientation="vertical",
            spacing=10
        )
        title_label=Label(
            text="MY CYCLE",
            font_size=30,
            size_hint=(1,0.5)
        )
        self.speed_label=Label(
            text="0",
            font_size=30,
            bold=True
        )
        self.unit_label=Label(
            text="km/h: ",
            font_size=30,
            size_hint=(1,0.7)
        )
        self.distance_label=Label(
            text="Distance:0.00km",
            font_size=20
        )
        self.graph=Graph(
            xlabel="Duration (seconds)",
            ylabel="Speed(km/h)",
            xmin=0,
            xmax=100,
            ymin=0,
            ymax=100,
            x_ticks_major=10,
            y_ticks_major=10,
            x_grid=True,
            y_grid=True
        )
        self.graph.opacity = 0
        self.graph.disabled = True
        self.plot=MeshLinePlot(
            color=[1,1,0,1],
            line_width=1.5
        )
        self.graph.add_plot(self.plot)
        speed_section.add_widget(self.distance_label)
        speed_section.add_widget(title_label)
        speed_section.add_widget(self.speed_label)
        speed_section.add_widget(self.speed_limit_label)
        speed_section.add_widget(self.unit_label)
        self.add_widget(self.graph)
        time_section=BoxLayout(
            orientation="horizontal",
            spacing=10,
            size_hint=(0.7,1)
        )
        self.time_label=Label(
            text="0.00",
            font_size=50,
            bold=True
        )
        time_section.add_widget(self.time_label)
        button_section=BoxLayout(
            orientation="vertical",
            spacing=30,
            size_hint=(0.5,1)
        )
        self.start_button=Button(
            text="START GPS",
            size_hint=(1,0.5)
        )
        self.stop_button=Button(
            text="STOP GPS",
            size_hint=(1,0.5)
        )
        button_section.add_widget(self.start_button)
        button_section.add_widget(self.stop_button)
        self.add_widget(speed_section)
        self.add_widget(button_section)
        self.add_widget(time_section)
    def display_time(self,duration):
        hours=int(duration //3600)
        minutes=int((duration % 3600)//60)
        self.time_label.text= f"{hours:02}:{minutes:02}" 
    def speed_limit (self,speed_km,speed_max):
        if speed_km > speed_max:
            self.speed_limit_label.text = "LIMIT PASSED!"
        elif speed_km >= speed_max:
            self.speed_limit_label.text = "LIMIT REACHED!"
        else:
            self.speed_limit_label.text=""   
    def display_speed(self, speed_km):
        self.speed_label.text = f"{speed_km:.2f}"
    def display_graph(self,speed_history):
        if not speed_history:
            return
        self.plot.points=speed_history
        self.graph.xmax=max(
            10,
            speed_history[-1][0]
        )
        self.graph.ymax=max(
            10,
            max(speed for duration,speed in speed_history) +10
            )
        self.graph.opacity=1
        self.graph.disabled=False