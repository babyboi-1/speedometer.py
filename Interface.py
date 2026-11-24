from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
class CycleInterface (BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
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
            font_size=75,
            bold=True
        )
        self.unit_label=Label(
            text="km/h",
            font_size=30,
            size_hint=(1,0.7)
        )
        self.distance_label=Label(
            text="Distance:0.00km",
            font_size=20
        )
        speed_section.add_widget(self.distance_label)
        speed_section.add_widget(title_label)
        speed_section.add_widget(self.speed_label)
        speed_section.add_widget(self.unit_label)
        time_section=BoxLayout(
            orientation="horizontal",
            spacing=10,
            size_hint=(0.7,1)
        )
        self.time_label=Label(
            text="0.00",
            font_size=70,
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