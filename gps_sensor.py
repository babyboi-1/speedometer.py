from plyer import gps
class GPSSensor:
    def __init__(self,on_location):
        self.on_location=on_location
    def start (self):
        gps.configure(
            on_location=self.on_location
        )
        gps.start(
            minTime=1000,
            minDistance=0
        )
    def stop(self):
        gps.stop()

