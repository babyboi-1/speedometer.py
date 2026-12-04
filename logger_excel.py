from openpyxl import Workbook,load_workbook
import os
name_file="speedometer.xlsx"
def speedometer_data(speed,elapsed_time):
    if os.path.exists(name_file):
        workbook=load_workbook(name_file)
        sheet=workbook.active
    else:
        workbook=Workbook()
        sheet=workbook.active
        sheet.append([
            "ID",
            "speed (km/h)"
            "Time (seconds)"
        ])
    speedometer_id=sheet.max_row + 1 
    sheet.append([
        speedometer_id,
        speed,
        elapsed_time
    ])
    workbook.save(name_file)
        