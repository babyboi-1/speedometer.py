from openpyxl import Workbook, load_workbook
from kivy.app import App
import os
def speedometer_data(speed, elapsed_time):
    app = App.get_running_app()
    name_file = os.path.join(app.user_data_dir, "logger.xlsx")
    if os.path.exists(name_file):
        workbook = load_workbook(name_file)
        sheet = workbook.active
    else:
        workbook = Workbook()
        sheet = workbook.active
        sheet.append([
            "ID",
            "Speed (km/h)",
            "Time (seconds)"
        ])
    speedometer_id = sheet.max_row + 1
    sheet.append([
        speedometer_id,
        speed,
        elapsed_time
    ])
    workbook.save(name_file)
        